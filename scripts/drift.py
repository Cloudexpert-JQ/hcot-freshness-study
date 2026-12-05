"""Daily: does each day-0 tag still point to the pinned digest?

A moved tag means the publisher shipped a rebuilt image; the pinned digest
(what a team approved and is still running) does not change.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import registry  # noqa: E402
from common import DRIFT, LOCK, iso, read_json, utcnow, write_json  # noqa: E402


def main():
    if not LOCK.exists():
        print("No lock file yet; skipping drift check.")
        return 0
    now = utcnow()
    rows = []
    for img in read_json(LOCK)["images"]:
        row = {"id": img["id"], "tag_ref": img["tag_ref"], "pinned": img["platform_digest"]}
        try:
            row["current"] = registry.resolve(img["tag_ref"])["platform_digest"]
            row["moved"] = row["current"] != img["platform_digest"]
        except Exception as e:
            row["error"] = str(e)[:200]
        rows.append(row)
        time.sleep(1)  # stay under anonymous registry rate limits
    write_json(DRIFT / f"{now:%Y-%m-%d}.json", {"checked_utc": iso(now), "images": rows})
    print(f"moved: {sum(1 for r in rows if r.get('moved'))}/{len(rows)}, errors: {sum(1 for r in rows if 'error' in r)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
