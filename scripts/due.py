"""Decide whether a scheduled job should do work now.

GitHub starts scheduled workflows late or drops them under load (observed
Dec 5-6, 2026: several 4-hour slots missed, daily report ~8 h late). The
workflows are therefore triggered every hour and this script lets a run
proceed only when work is due. A dispatch with force=true always proceeds;
an outside scheduler dispatches without force, so the same due rules apply.

Usage: due.py rescan|daily   -> prints due=true/false (and appends to $GITHUB_OUTPUT)
"""
import datetime as dt
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import LOCK, REPORTS, RUNS, utcnow  # noqa: E402

RESCAN_EVERY = dt.timedelta(hours=4)
TOLERANCE = dt.timedelta(minutes=20)   # a run started at 3h40m+ counts as due
DAILY_AFTER_UTC_HOUR = 12


def last_run_time():
    files = sorted(RUNS.glob("*/*.json.gz"))
    if not files:
        return None
    p = files[-1]
    return dt.datetime.strptime(p.parent.name + p.name[:5], "%Y-%m-%d%H%MZ").replace(tzinfo=dt.timezone.utc)


def rescan_due(now):
    if not LOCK.exists():
        return False
    last = last_run_time()
    return last is None or now - last >= RESCAN_EVERY - TOLERANCE


def daily_due(now):
    if not LOCK.exists():
        return False
    today = REPORTS / "daily" / f"{now:%Y-%m-%d}.md"
    yesterday = REPORTS / "daily" / f"{now - dt.timedelta(days=1):%Y-%m-%d}.md"
    if now.hour >= DAILY_AFTER_UTC_HOUR:
        return not today.exists()
    return not yesterday.exists()  # catch up a report GitHub never started


def main():
    job = sys.argv[1]
    now = utcnow()
    if os.environ.get("FORCE", "").lower() == "true":
        due = True
    else:
        due = rescan_due(now) if job == "rescan" else daily_due(now)
    line = f"due={'true' if due else 'false'}"
    print(line)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
