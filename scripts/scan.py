"""One rescan: scan every pinned image's day-0 SBOM with the current Trivy and
Grype databases, and store a compact, dated result.

The image bytes never change (pinned digest, fixed SBOM); only the
vulnerability knowledge does. That is the variable this study measures.
"""
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import normalize  # noqa: E402
from common import LOCK, RUNS, SBOM, gunzip_to, iso, read_json, run, tool_versions, utcnow, write_json  # noqa: E402


def db_status(update=True):
    db = {}
    if update:
        rc, _, err = run(["trivy", "image", "--download-db-only", "--quiet"], timeout=900)
        db["trivy_update_rc"] = rc
        if rc != 0:
            db["trivy_update_error"] = err[-300:]
        rc, _, err = run(["grype", "db", "update"], timeout=900)
        db["grype_update_rc"] = rc
        if rc != 0:
            db["grype_update_error"] = err[-300:]
    rc, out, _ = run(["trivy", "version", "--format", "json"], timeout=60)
    try:
        v = json.loads(out).get("VulnerabilityDB") or {}
        db["trivy"] = {k: v.get(k) for k in ("Version", "UpdatedAt", "NextUpdate", "DownloadedAt")}
    except ValueError:
        db["trivy"] = {"raw": out[-300:]}
    rc, out, _ = run(["grype", "db", "status", "-o", "json"], timeout=60)
    try:
        db["grype"] = json.loads(out)
    except ValueError:
        db["grype"] = {"raw": out[-300:]}
    return db


def scan_sboms(images):
    findings, errors = [], {}
    env = {"GRYPE_DB_AUTO_UPDATE": "false", "GRYPE_CHECK_FOR_APP_UPDATE": "false"}
    with tempfile.TemporaryDirectory() as tmp:
        for img in images:
            ident = img["id"]
            cdx, sj = os.path.join(tmp, "s.cdx.json"), os.path.join(tmp, "s.syft.json")
            gunzip_to(SBOM / f"{ident}.cdx.json.gz", cdx)
            gunzip_to(SBOM / f"{ident}.syft.json.gz", sj)
            rc, out, err = run(["trivy", "sbom", "--quiet", "--skip-db-update", "--skip-java-db-update",
                                "--format", "json", cdx], timeout=600)
            if rc == 0:
                findings += normalize.trivy(json.loads(out), ident)
            else:
                errors[f"{ident}/trivy"] = err[-300:]
            rc, out, err = run(["grype", "--quiet", "-o", "json", f"sbom:{sj}"], timeout=600, env=env)
            if rc == 0:
                findings += normalize.grype(json.loads(out), ident)
            else:
                errors[f"{ident}/grype"] = err[-300:]
    return normalize.dedupe(findings), errors


def main():
    if not LOCK.exists():
        print("No data/images.lock.json yet: run the Bootstrap workflow first. Nothing to do.")
        return 0
    lock = read_json(LOCK)
    started = utcnow()
    db = db_status(update=True)
    findings, errors = scan_sboms(lock["images"])
    finished = utcnow()
    rec = {
        "run_utc": iso(started), "finished_utc": iso(finished),
        "github_run_id": os.environ.get("GITHUB_RUN_ID"), "event": os.environ.get("GITHUB_EVENT_NAME"),
        "tools": tool_versions(), "db": db,
        "images_total": len(lock["images"]), "errors": errors, "findings": findings,
    }
    out = RUNS / started.strftime("%Y-%m-%d") / (started.strftime("%H%MZ") + ".json.gz")
    write_json(out, rec, gz=True)
    print(f"{out.relative_to(LOCK.parent.parent)}: {len(findings)} findings, {len(errors)} errors")
    # A run where most scans failed is a failed run: make the workflow go red.
    return 1 if len(errors) > len(lock["images"]) else 0


if __name__ == "__main__":
    sys.exit(main())
