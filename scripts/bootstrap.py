"""Day 0: pin every image to its linux/amd64 digest, record SBOMs, and check
that scanning the SBOM gives the same findings as scanning the image itself.

Run once (workflow_dispatch). Refuses to overwrite an existing lock file unless
--force is given, so the study's day-0 record cannot be replaced by accident.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import normalize  # noqa: E402
import registry  # noqa: E402
from common import (DAY0, LOCK, SBOM, gzip_file, iso, read_images, run,  # noqa: E402
                    tool_versions, utcnow, write_json)
from scan import db_status, scan_sboms  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only", help="comma-separated image ids (testing)")
    args = ap.parse_args()
    if LOCK.exists() and not args.force:
        sys.exit(f"{LOCK} exists; day 0 is already recorded. Use --force only to restart the study.")

    started = utcnow()
    images = read_images()
    if args.only:
        keep = set(args.only.split(","))
        images = [i for i in images if i[0] in keep]

    db = db_status(update=True)
    pinned, failed, direct = [], [], []
    SBOM.mkdir(parents=True, exist_ok=True)

    for ident, ref in images:
        print(f"[{ident}] {ref}", flush=True)
        try:
            r = registry.resolve(ref)
        except Exception as e:  # registry errors are recorded, not fatal
            failed.append({"id": ident, "ref": ref, "stage": "resolve", "error": str(e)[:300]})
            continue
        pref = registry.pinned(ref, r["platform_digest"])
        cdx, sj = SBOM / f"{ident}.cdx.json", SBOM / f"{ident}.syft.json"

        rc, _, err = run(["trivy", "image", "--quiet", "--image-src", "remote", "--platform", "linux/amd64", "--skip-db-update",
                          "--format", "cyclonedx", "--output", str(cdx), pref], timeout=1200)
        if rc != 0:
            failed.append({"id": ident, "ref": ref, "stage": "trivy-sbom", "error": err[-300:]})
            continue
        rc, _, err = run(["syft", "scan", "--quiet", "--platform", "linux/amd64",
                          "-o", f"syft-json={sj}", f"registry:{pref}"], timeout=1200)
        if rc != 0:
            cdx.unlink(missing_ok=True)
            failed.append({"id": ident, "ref": ref, "stage": "syft-sbom", "error": err[-300:]})
            continue

        # Direct image scans, for the SBOM-vs-image equivalence check.
        rc, out, err = run(["trivy", "image", "--quiet", "--image-src", "remote", "--platform", "linux/amd64", "--skip-db-update",
                            "--format", "json", pref], timeout=1200)
        if rc == 0:
            direct += normalize.trivy(json.loads(out), ident)
        rc, out, err = run(["grype", "--quiet", "--platform", "linux/amd64", "-o", "json", f"registry:{pref}"],
                           timeout=1200, env={"GRYPE_DB_AUTO_UPDATE": "false"})
        if rc == 0:
            direct += normalize.grype(json.loads(out), ident)

        gzip_file(cdx, str(cdx) + ".gz")
        gzip_file(sj, str(sj) + ".gz")
        pinned.append({"id": ident, "tag_ref": ref, "pinned_ref": pref,
                       "index_digest": r["index_digest"], "platform_digest": r["platform_digest"],
                       "resolved_utc": iso(utcnow())})

    # Scan the SBOMs right away with the same databases and compare.
    via_sbom, errors = scan_sboms(pinned)
    direct = normalize.dedupe(direct)
    dk = {normalize.key(f) for f in direct}
    sk = {normalize.key(f) for f in via_sbom}
    eq = {"direct_findings": len(dk), "sbom_findings": len(sk),
          "only_direct": len(dk - sk), "only_sbom": len(sk - dk),
          "examples_only_direct": sorted(map(list, dk - sk))[:25],
          "examples_only_sbom": sorted(map(list, sk - dk))[:25]}

    write_json(DAY0 / "direct-scan.json.gz", {"run_utc": iso(started), "db": db, "findings": direct}, gz=True)
    write_json(DAY0 / "sbom-scan.json.gz", {"run_utc": iso(started), "db": db, "errors": errors,
                                            "findings": via_sbom}, gz=True)
    write_json(DAY0 / "equivalence.json", eq)
    write_json(LOCK, {"created_utc": iso(started), "finished_utc": iso(utcnow()), "tools": tool_versions(),
                      "db": db, "platform": "linux/amd64", "images": pinned, "failed": failed})
    print(f"pinned {len(pinned)}, failed {len(failed)}; equivalence: {json.dumps({k: v for k, v in eq.items() if not k.startswith('examples')})}")
    return 0 if pinned else 1


if __name__ == "__main__":
    sys.exit(main())
