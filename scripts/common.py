import datetime as dt
import gzip
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(os.environ.get("STUDY_ROOT") or Path(__file__).resolve().parent.parent)
DATA = ROOT / "data"
LOCK = DATA / "images.lock.json"
SBOM = DATA / "sbom"
RUNS = DATA / "runs"
DRIFT = DATA / "drift"
DAY0 = DATA / "day0"
REPORTS = ROOT / "reports"


def utcnow():
    if os.environ.get("STUDY_NOW"):  # tests only
        return parse_iso(os.environ["STUDY_NOW"])
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def iso(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_iso(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)


def read_images(path=None):
    out = []
    for line in Path(path or ROOT / "images.txt").read_text().splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            ident, ref = line.split()
            out.append((ident, ref))
    return out


def write_json(path, obj, gz=False):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(obj, indent=None if gz else 2, sort_keys=True).encode()
    if gz:
        # mtime=0 keeps the gzip bytes deterministic for identical content
        with open(path, "wb") as fh, gzip.GzipFile(fileobj=fh, mode="wb", mtime=0) as g:
            g.write(data)
    else:
        path.write_bytes(data + b"\n")


def read_json(path):
    path = Path(path)
    if path.suffix == ".gz":
        with gzip.open(path, "rb") as g:
            return json.load(g)
    return json.loads(path.read_text())


def gzip_file(src, dst):
    with open(src, "rb") as fi, open(dst, "wb") as fh, gzip.GzipFile(fileobj=fh, mode="wb", mtime=0) as g:
        g.write(fi.read())
    os.remove(src)


def gunzip_to(src, dst):
    with gzip.open(src, "rb") as g, open(dst, "wb") as fo:
        fo.write(g.read())


def run(cmd, timeout=900, env=None):
    """Run a command; return (returncode, stdout, stderr-tail)."""
    e = dict(os.environ, **(env or {}))
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=e)
        return p.returncode, p.stdout, p.stderr[-2000:]
    except subprocess.TimeoutExpired:
        return 124, "", f"timeout after {timeout}s"


def tool_versions():
    v = {}
    for name, cmd in {"trivy": ["trivy", "--version"], "grype": ["grype", "version"], "syft": ["syft", "version"]}.items():
        rc, out, _ = run(cmd, timeout=60)
        line = next((l for l in out.splitlines() if l.lower().startswith("version")), out.strip()[:80])
        v[name] = line.split(":", 1)[-1].strip() if rc == 0 else "unavailable"
    return v
