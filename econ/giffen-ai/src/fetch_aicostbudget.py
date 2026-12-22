"""Fetch the AICostBudget pricing dataset: dated snapshots, events, per-model records.

Repo: https://github.com/aicostbudget/ai-api-pricing-data (CC BY 4.0 data).
Gives dated full price snapshots (2026-07-05 .. present) plus explicit
price-change events with effective dates.
"""
import json
import pathlib
import sys
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw" / "aicostbudget"
OUT.mkdir(parents=True, exist_ok=True)

API = "https://api.github.com/repos/aicostbudget/ai-api-pricing-data/contents"
RAW = "https://raw.githubusercontent.com/aicostbudget/ai-api-pricing-data/main"
UA = {"User-Agent": "giffen-ai-study"}


def get(url, binary: bool = False):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as resp:
        payload = resp.read()
    return payload if binary else payload.decode("utf-8")


def gh_json(url: str):
    return json.loads(get(url))


def main() -> None:
    # 1) snapshot directory listing
    listing = gh_json(f"{API}/data/snapshots")
    if not isinstance(listing, list):
        print("unexpected GitHub API response:", listing, file=sys.stderr)
        sys.exit(1)
    snap_dir = OUT / "snapshots"
    snap_dir.mkdir(exist_ok=True)
    dates = [f["name"] for f in listing if f["type"] == "dir"]
    print(f"{len(dates)} snapshots: {dates[0]} .. {dates[-1]}")

    manifest = []
    for i, d in enumerate(dates):
        dest = snap_dir / d / "prices.json"
        if dest.exists():
            manifest.append(d)
            continue
        dest.parent.mkdir(exist_ok=True)
        # find prices.json within snapshot dir
        files = gh_json(f"{API}/data/snapshots/{d}")
        names = [f["name"] for f in files] if isinstance(files, list) else []
        if "prices.json" not in names:
            print(f"  {d}: no prices.json ({names})")
            continue
        for attempt in range(3):
            try:
                dest.write_bytes(get(f"{RAW}/data/snapshots/{d}/prices.json", binary=True))
                print(f"  snapshot {d} -> {dest.stat().st_size:,} bytes")
                manifest.append(d)
                break
            except Exception as exc:  # noqa: BLE001
                print(f"  retry {d}: {exc}")
                time.sleep(3 * (attempt + 1))
        time.sleep(0.4)

    # 2) events + successor transitions
    for fname in ("events.jsonl", "successor-transitions.json"):
        dest = OUT / fname
        if not dest.exists():
            dest.write_bytes(get(f"{RAW}/data/price-change-events/{fname}", binary=True))
        print(f"events file: {fname} ({dest.stat().st_size:,} bytes)")

    (OUT / "snapshot_manifest.json").write_text(json.dumps(sorted(set(manifest)), indent=1))
    print("done")


if __name__ == "__main__":
    main()
