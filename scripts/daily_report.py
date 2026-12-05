"""Daily report: what changed for the same, unchanged image bytes.

Baseline = the day-0 SBOM scan made at pinning time (data/day0/sbom-scan.json.gz).
Compares the latest rescan with the baseline and with the last rescan before
the 24-hour window. Writes reports/daily/<date>.md and reports/latest.md.
Prints the report path on the last line.

Illustrative gate used here (not a recommendation): an image "passes" for a
scanner if that scanner reports no CRITICAL or HIGH finding with a fixed
version available.
"""
import argparse
import datetime as dt
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import normalize  # noqa: E402
from common import DAY0, DRIFT, LOCK, REPORTS, RUNS, parse_iso, read_json, utcnow  # noqa: E402

SCANNERS = ("trivy", "grype")
BLOCKING = {"CRITICAL", "HIGH"}
EXPECTED_PER_DAY = 6  # every 4 hours


def blocking(f):
    return f["sev"] in BLOCKING and bool(f["fix"])


def gate(findings, images):
    """{scanner: set(image ids that pass)}"""
    fails = {s: set() for s in SCANNERS}
    for f in findings:
        if blocking(f):
            fails[f["sc"]].add(f["img"])
    return {s: set(images) - fails[s] for s in SCANNERS}


def load_runs():
    runs = []
    for p in sorted(RUNS.glob("*/*.json.gz")):
        r = read_json(p)
        r["_path"] = p
        r["_t"] = parse_iso(r["run_utc"])
        runs.append(r)
    return runs


def db_label(db):
    t = (db.get("trivy") or {}).get("UpdatedAt") or "?"
    g = db.get("grype") or {}
    g = g.get("built") or g.get("Built") or g.get("raw", "?")
    return f"trivy DB {str(t)[:16]}, grype DB {str(g)[:16]}"


def by_scanner(findings, pred=lambda f: True):
    c = Counter(f["sc"] for f in findings if pred(f))
    return {s: c.get(s, 0) for s in SCANNERS}


def fmt(d):
    return " / ".join(f"{d[s]}" for s in SCANNERS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--now", help="report time, ISO UTC (testing)")
    args = ap.parse_args()
    now = parse_iso(args.now) if args.now else utcnow()
    date = now.strftime("%Y-%m-%d")
    lines = [f"# Daily report — {date}", ""]

    if not LOCK.exists():
        lines.append("Bootstrap has not run yet: no pinned images, nothing to report.")
        return write(lines, date)

    lock = read_json(LOCK)
    ids = [i["id"] for i in lock["images"]]
    base = read_json(DAY0 / "sbom-scan.json.gz")
    base_t = parse_iso(base["run_utc"])
    runs = load_runs()
    window = [r for r in runs if now - dt.timedelta(hours=24) < r["_t"] <= now]
    before = [r for r in runs if r["_t"] <= now - dt.timedelta(hours=24)]
    days = (now - base_t).total_seconds() / 86400

    lines += [f"Study day {days:.1f} · {len(ids)} images pinned {base_t:%Y-%m-%d %H:%M} UTC · "
              f"columns are **trivy / grype**", ""]

    # --- run health ---
    lines += ["## Run health (last 24 h)", ""]
    # On the first day, fewer than 6 slots have passed since bootstrap.
    hours = min(24.0, (now - base_t).total_seconds() / 3600)
    expected = max(1, min(EXPECTED_PER_DAY, int(hours // 4)))
    status = "OK" if len(window) >= expected - 1 else "**MISSING RUNS**"
    lines.append(f"- Rescans: {len(window)} of {expected} expected — {status}")
    for r in window:
        lines.append(f"  - {r['run_utc']}: {len(r['findings'])} findings, {len(r['errors'])} scan errors; {db_label(r['db'])}")
    if not window:
        lines += ["", "No rescans in the last 24 hours. Check the Actions tab."]
        return write(lines, date)

    latest = window[-1]
    prev = before[-1] if before else base
    L, B, P = latest["findings"], base["findings"], prev["findings"]
    kL, kB, kP = ({normalize.key(f) for f in x} for x in (L, B, P))

    # --- totals ---
    lines += ["", "## Findings on unchanged images", "",
              "| | day 0 | 24 h ago | now |", "|---|---|---|---|"]
    lines.append(f"| all findings | {fmt(by_scanner(B))} | {fmt(by_scanner(P))} | {fmt(by_scanner(L))} |")
    lines.append(f"| critical/high with fix | {fmt(by_scanner(B, blocking))} | {fmt(by_scanner(P, blocking))} | {fmt(by_scanner(L, blocking))} |")
    lines.append(f"| in language packages | {fmt(by_scanner(B, lambda f: f['cls'] == 'lang'))} | "
                 f"{fmt(by_scanner(P, lambda f: f['cls'] == 'lang'))} | {fmt(by_scanner(L, lambda f: f['cls'] == 'lang'))} |")
    new_day0 = [f for f in L if normalize.key(f) not in kB]
    new_24h = [f for f in L if normalize.key(f) not in kP]
    gone_24h = [f for f in P if normalize.key(f) not in kL]
    lines += ["", f"- New since day 0: {fmt(by_scanner(new_day0))} "
                  f"(critical/high with fix: {fmt(by_scanner(new_day0, blocking))})",
              f"- New in last 24 h: {fmt(by_scanner(new_24h))}; no longer reported: {fmt(by_scanner(gone_24h))}"]

    # --- gate ---
    gB, gL = gate(B, ids), gate(L, ids)
    lines += ["", "## Illustrative gate (no critical/high with a fix)", ""]
    for s in SCANNERS:
        flipped = sorted(gB[s] - gL[s])
        lines.append(f"- {s}: passed at day 0 {len(gB[s])}/{len(ids)}, still passing {len(gB[s] & gL[s])}; "
                     f"day-0 pass no longer true for {len(flipped)}" + (f" ({', '.join(flipped[:12])})" if flipped else ""))

    # --- new findings detail ---
    if new_24h:
        order = {s: i for i, s in enumerate(normalize.SEVERITIES)}
        top = sorted(new_24h, key=lambda f: (order[f["sev"]], f["img"], f["id"]))[:15]
        lines += ["", "## New in the last 24 h (top 15 by severity)", "",
                  "| image | scanner | id | package | sev | fix |", "|---|---|---|---|---|---|"]
        for f in top:
            lines.append(f"| {f['img']} | {f['sc']} | {f['id']} | {f['pkg']} {f['ver']} | {f['sev']} | {f['fix'] or '—'} |")

    # --- drift ---
    dfile = DRIFT / f"{date}.json"
    if dfile.exists():
        d = read_json(dfile)["images"]
        moved = [r["id"] for r in d if r.get("moved")]
        errs = [r["id"] for r in d if "error" in r]
        lines += ["", "## Upstream tags", "",
                  f"- Tag now points to a newer image than the pinned one: {len(moved)}/{len(d)}"
                  + (f" ({', '.join(moved[:15])})" if moved else ""),
                  f"- Tag lookups failed: {len(errs)}"]

    if latest["errors"]:
        lines += ["", "## Scan errors in the latest run", ""]
        lines += [f"- {k}: {v.strip().splitlines()[-1][:160] if v.strip() else 'error'}" for k, v in list(latest["errors"].items())[:10]]

    lines += ["", "_Automated report. Counts are computed by scripts/daily_report.py from the committed data._"]
    return write(lines, date)


def write(lines, date):
    text = "\n".join(lines) + "\n"
    out = REPORTS / "daily" / f"{date}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text)
    (REPORTS / "latest.md").write_text(text)
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
