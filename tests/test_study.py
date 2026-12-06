"""Offline tests: parsers, registry ref parsing, and a full rescan -> daily
report cycle with stub scanner binaries that print fixture JSON."""
import gzip
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(REPO / "scripts"))
import normalize  # noqa: E402
import registry  # noqa: E402

FIX = HERE / "fixtures"

STUB_TRIVY = """#!/usr/bin/env bash
case "$*" in
  *version*--format*json*) echo '{"Version":"0.76.2","VulnerabilityDB":{"Version":2,"UpdatedAt":"2026-12-04T06:00:00Z"}}';;
  --version*) echo 'Version: 0.76.2';;
  *download-db-only*) exit 0;;
  sbom*) cat "$TRIVY_FIXTURE";;
  *) exit 2;;
esac
"""
STUB_GRYPE = """#!/usr/bin/env bash
case "$*" in
  "db update") exit 0;;
  "db status -o json") echo '{"built":"2026-12-04T03:00:00Z","schemaVersion":"v6"}';;
  version) echo 'Version: 0.122.1';;
  *sbom:*) cat "$GRYPE_FIXTURE";;
  *) exit 2;;
esac
"""


class Parsers(unittest.TestCase):
    def test_trivy(self):
        f = normalize.trivy(json.loads((FIX / "trivy.json").read_text()), "img1")
        self.assertEqual(len(f), 3)
        self.assertEqual({x["cls"] for x in f}, {"os", "lang"})
        zlib = next(x for x in f if x["pkg"] == "zlib1g")
        self.assertEqual((zlib["fix"], zlib["st"], zlib["sev"]), ("", "will_not_fix", "CRITICAL"))

    def test_grype(self):
        f = normalize.grype(json.loads((FIX / "grype.json").read_text()), "img1")
        self.assertEqual([x["cls"] for x in f], ["os", "lang"])
        self.assertEqual(f[0]["sev"], "HIGH")
        self.assertEqual(f[1]["fix"], "")

    def test_refs(self):
        self.assertEqual(registry.parse_ref("public.ecr.aws/docker/library/python:3.13-slim"),
                         ("public.ecr.aws", "docker/library/python", "3.13-slim"))
        self.assertEqual(registry.parse_ref("registry.k8s.io/coredns/coredns:v1.12.0"),
                         ("registry.k8s.io", "coredns/coredns", "v1.12.0"))
        self.assertEqual(registry.parse_ref("python:3.12"), ("registry-1.docker.io", "library/python", "3.12"))
        self.assertEqual(registry.parse_ref("localhost:5000/x@sha256:ab"), ("localhost:5000", "x", "sha256:ab"))
        self.assertEqual(registry.pinned("gcr.io/distroless/static-debian12:latest", "sha256:ab"),
                         "gcr.io/distroless/static-debian12@sha256:ab")


class Resolve(unittest.TestCase):
    def test_index_picks_linux_amd64(self):
        idx = {"mediaType": "application/vnd.oci.image.index.v1+json", "manifests": [
            {"digest": "sha256:arm", "platform": {"os": "linux", "architecture": "arm64", "variant": "v8"}},
            {"digest": "sha256:att", "platform": {"os": "unknown", "architecture": "unknown"}},
            {"digest": "sha256:amd", "platform": {"os": "linux", "architecture": "amd64"}}]}
        orig = registry._get
        registry._get = lambda *a, **k: ("sha256:idx", "application/vnd.oci.image.index.v1+json", json.dumps(idx).encode())
        try:
            self.assertEqual(registry.resolve("x.io/a:1"),
                             {"index_digest": "sha256:idx", "platform_digest": "sha256:amd",
                              "media_type": "application/vnd.oci.image.index.v1+json"})
        finally:
            registry._get = orig

    def test_single_manifest(self):
        body = json.dumps({"mediaType": "application/vnd.oci.image.manifest.v1+json", "layers": []}).encode()
        orig = registry._get
        registry._get = lambda *a, **k: (None, "application/vnd.oci.image.manifest.v1+json", body)
        try:
            import hashlib
            r = registry.resolve("x.io/a:1")
            self.assertEqual(r["platform_digest"], "sha256:" + hashlib.sha256(body).hexdigest())
            self.assertIsNone(r["index_digest"])
        finally:
            registry._get = orig


class Cycle(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.bin = self.root / "bin"
        self.bin.mkdir()
        for name, body in (("trivy", STUB_TRIVY), ("grype", STUB_GRYPE),
                           ("syft", "#!/usr/bin/env bash\necho 'Version: 1.57.2'\n")):
            p = self.bin / name
            p.write_text(body)
            p.chmod(p.stat().st_mode | stat.S_IEXEC)
        data = self.root / "data"
        (data / "sbom").mkdir(parents=True)
        (data / "day0").mkdir()
        for img in ("img1", "img2"):
            for ext in ("cdx.json.gz", "syft.json.gz"):
                with gzip.open(data / "sbom" / f"{img}.{ext}", "wb") as g:
                    g.write(b"{}")
        lock = {"created_utc": "2026-12-04T10:00:00Z", "images": [
            {"id": "img1", "tag_ref": "x/a:1", "platform_digest": "sha256:1"},
            {"id": "img2", "tag_ref": "x/b:1", "platform_digest": "sha256:2"}]}
        (data / "images.lock.json").write_text(json.dumps(lock))
        # day 0: grype only reports the HIGH; trivy reports nothing yet
        base = [dict(f, img="img1") for f in normalize.grype(json.loads((FIX / "grype.json").read_text()), "img1")[:1]]
        with gzip.open(data / "day0" / "sbom-scan.json.gz", "wt") as g:
            json.dump({"run_utc": "2026-12-04T10:00:00Z", "db": {}, "errors": {}, "findings": base}, g)
        self.empty = self.root / "empty.json"
        self.empty.write_text('{"Results": []}')
        self.empty_g = self.root / "empty_g.json"
        self.empty_g.write_text('{"matches": []}')

    def tearDown(self):
        shutil.rmtree(self.root)

    def run_py(self, script, now, trivy_fix, grype_fix, *args):
        env = dict(os.environ, STUDY_ROOT=str(self.root), STUDY_NOW=now,
                   PATH=f"{self.bin}:{os.environ['PATH']}",
                   TRIVY_FIXTURE=str(trivy_fix), GRYPE_FIXTURE=str(grype_fix))
        return subprocess.run([sys.executable, str(REPO / "scripts" / script), *args],
                              env=env, capture_output=True, text=True)

    def test_rescan_then_report(self):
        r = self.run_py("scan.py", "2026-12-04T12:17:00Z", self.empty, FIX / "grype.json")
        self.assertEqual(r.returncode, 0, r.stderr)
        r = self.run_py("scan.py", "2026-12-05T08:17:00Z", FIX / "trivy.json", FIX / "grype.json")
        self.assertEqual(r.returncode, 0, r.stderr)
        run2 = json.load(gzip.open(self.root / "data/runs/2026-12-05/0817Z.json.gz"))
        # 3 trivy + 2 grype findings per image, two images
        self.assertEqual(len(run2["findings"]), 10)
        self.assertEqual(run2["db"]["trivy"]["UpdatedAt"], "2026-12-04T06:00:00Z")
        self.assertEqual(run2["db"]["grype"]["built"], "2026-12-04T03:00:00Z")

        r = self.run_py("daily_report.py", "2026-12-05T12:47:00Z", self.empty, self.empty_g,
                        "--now", "2026-12-05T12:47:00Z")
        self.assertEqual(r.returncode, 0, r.stderr)
        rep = (self.root / "reports/latest.md").read_text()
        self.assertIn("Rescans: 1 of 6 expected — **MISSING RUNS**", rep)
        # trivy: openssl HIGH with fix appears on both images -> both day-0 passes flip
        self.assertIn("- trivy: passed at day 0 2/2, still passing 0; day-0 pass no longer true for 2 (img1, img2)", rep)
        # grype: img1 already failed at day 0 (HIGH with fix), img2 passed and now fails
        self.assertIn("- grype: passed at day 0 1/2, still passing 0; day-0 pass no longer true for 1 (img2)", rep)
        self.assertIn("| all findings | 0 / 1 | 0 / 4 | 6 / 4 |", rep)
        self.assertIn("CVE-2025-0001", rep)

    def test_scan_without_lock_is_a_noop(self):
        (self.root / "data/images.lock.json").unlink()
        r = self.run_py("scan.py", "2026-12-04T12:17:00Z", self.empty, self.empty_g)
        self.assertEqual(r.returncode, 0)
        self.assertIn("Bootstrap", r.stdout)


if __name__ == "__main__":
    unittest.main()


class Due(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        (self.root / "data/runs/2026-12-06").mkdir(parents=True)
        (self.root / "data/images.lock.json").write_text("{}")
        (self.root / "data/runs/2026-12-06/1329Z.json.gz").write_bytes(b"")
        (self.root / "reports/daily").mkdir(parents=True)
        (self.root / "reports/daily/2026-12-05.md").write_text("x")

    def tearDown(self):
        shutil.rmtree(self.root)

    def due(self, job, now, event="schedule"):
        env = dict(os.environ, STUDY_ROOT=str(self.root), STUDY_NOW=now, GITHUB_EVENT_NAME=event)
        env.pop("GITHUB_OUTPUT", None)
        r = subprocess.run([sys.executable, str(REPO / "scripts/due.py"), job], env=env,
                           capture_output=True, text=True)
        return r.stdout.strip()

    def test_rescan(self):
        self.assertEqual(self.due("rescan", "2026-12-06T15:17:00Z"), "due=false")
        self.assertEqual(self.due("rescan", "2026-12-06T17:10:00Z"), "due=true")
        self.assertEqual(self.due("rescan", "2026-12-06T15:17:00Z", "workflow_dispatch"), "due=true")

    def test_daily(self):
        self.assertEqual(self.due("daily", "2026-12-06T11:47:00Z"), "due=false")   # yesterday exists
        self.assertEqual(self.due("daily", "2026-12-06T12:47:00Z"), "due=true")    # today missing
        (self.root / "reports/daily/2026-12-06.md").write_text("x")
        self.assertEqual(self.due("daily", "2026-12-06T13:47:00Z"), "due=false")
        self.assertEqual(self.due("daily", "2026-12-08T03:47:00Z"), "due=true")    # catch up 12-07
