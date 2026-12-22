"""Reconstruct dated AI-service price histories from two public datasets.

Source 1: pydantic/genai-prices git history (prices/data.json up to 2026-07-25,
then prices/new_data/v2/data.json). Every commit is a dated observation of each
provider's model-level list prices (USD per 1M tokens).

Source 2: aicostbudget/ai-api-pricing-data dated snapshots (2026-07-05..).

Outputs (data/processed/):
  price_intervals_genai.csv  - (provider, model, valid_from, valid_to, input, output)
  price_intervals_aicost.csv - same shape from AICostBudget snapshots
  price_events.csv           - dated price changes (up or down) from both sources
"""
import csv
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)

GENAI = RAW / "genai-prices"
OLD_PATH = "prices/data.json"
NEW_PATH = "prices/new_data/v2/data.json"


def git(*args: str) -> str:
    res = subprocess.run(
        ["git", "-C", str(GENAI), *args], capture_output=True, text=True, check=True
    )
    return res.stdout


def commit_list(path: str) -> list:
    """[(sha, date)] oldest-first for commits touching path."""
    out = git("log", "--reverse", "--format=%H %ad", "--date=short", "--", path)
    rows = []
    for line in out.strip().splitlines():
        if not line:
            continue
        sha, date = line.split()
        rows.append((sha, date))
    return rows


def parse_prices_block(prices):
    """genai-prices: dict, or list of {constraint?, prices} entries.

    Returns (input, output, cache_read) using the unconstrained/base entry.
    """
    if isinstance(prices, dict):
        block = prices
    elif isinstance(prices, list):
        plain = [p for p in prices if isinstance(p, dict) and "constraint" not in p]
        block = plain[0] if plain else prices[0]
        if not isinstance(block, dict) or "prices" not in block and "input_mtok" not in block:
            # entry itself holds prices
            block = block.get("prices", {}) if isinstance(block, dict) else {}
    else:
        return None
    if "prices" in block and isinstance(block["prices"], dict):
        block = block["prices"]
    try:
        inp = float(block.get("input_mtok"))
        out = float(block.get("output_mtok"))
    except (TypeError, ValueError):
        return None
    cr = block.get("cache_read_mtok")
    if not isinstance(cr, (int, float)):
        cr = None
    return inp, out, (float(cr) if cr is not None else None)


def extract_genai(payload: str, date: str, rows: list) -> None:
    try:
        data = json.loads(payload)
    except json.JSONDecodeError:
        return
    if not isinstance(data, list):
        return
    for prov in data:
        if not isinstance(prov, dict):
            continue
        pid = prov.get("id")
        for model in prov.get("models") or []:
            if not isinstance(model, dict):
                continue
            mid = model.get("id")
            parsed = parse_prices_block(model.get("prices"))
            if mid and parsed:
                rows.append(
                    {
                        "date": date,
                        "provider": pid,
                        "model": mid,
                        "input": parsed[0],
                        "output": parsed[1],
                        "cache_read": parsed[2],
                    }
                )


def build_genai() -> list:
    rows: list = []
    for path in (OLD_PATH, NEW_PATH):
        commits = commit_list(path)
        print(f"{path}: {len(commits)} commits ({commits[0][1]}..{commits[-1][1]})")
        for sha, date in commits:
            try:
                payload = git("show", f"{sha}:{path}")
            except subprocess.CalledProcessError:
                continue
            extract_genai(payload, date, rows)
    # de-duplicate (same date/model, keep first)
    seen, uniq = set(), []
    for r in rows:
        key = (r["date"], r["provider"], r["model"])
        if key in seen:
            continue
        seen.add(key)
        uniq.append(r)
    uniq.sort(key=lambda r: (r["provider"] or "", r["model"] or "", r["date"]))
    return uniq


def build_aicost() -> list:
    snap_dir = RAW / "aicostbudget" / "snapshots"
    rows: list = []
    for snap in sorted(snap_dir.iterdir()):
        f = snap / "prices.json"
        if not f.exists():
            continue
        data = json.loads(f.read_text())
        for m in data.get("models", []):
            pr = m.get("pricing") or {}
            inp, out = pr.get("input"), pr.get("output")
            if inp is None or out is None:
                continue
            rows.append(
                {
                    "date": snap.name,
                    "provider": m.get("provider_id"),
                    "model": m.get("model_id"),
                    "input": float(inp),
                    "output": float(out),
                    "cache_read": pr.get("cached_input"),
                }
            )
    rows.sort(key=lambda r: (r["provider"] or "", r["model"] or "", r["date"]))
    return rows


def intervals(rows: list) -> list:
    """Collapse consecutive identical-price observations into intervals."""
    by_key: dict = {}
    for r in rows:
        by_key.setdefault((r["provider"], r["model"]), []).append(r)
    out = []
    for (prov, model), obs in by_key.items():
        obs.sort(key=lambda r: r["date"])
        start = obs[0]["date"]
        prev = obs[0]
        for cur in obs[1:]:
            if (cur["input"], cur["output"]) != (prev["input"], prev["output"]):
                out.append(
                    {
                        "provider": prov,
                        "model": model,
                        "valid_from": start,
                        "valid_to": cur["date"],
                        "input": prev["input"],
                        "output": prev["output"],
                        "cache_read": prev["cache_read"],
                    }
                )
                start = cur["date"]
                prev = cur
        out.append(
            {
                "provider": prov,
                "model": model,
                "valid_from": start,
                "valid_to": "",
                "input": prev["input"],
                "output": prev["output"],
                "cache_read": prev["cache_read"],
            }
        )
    return out


def events(rows: list, source: str) -> list:
    by_key: dict = {}
    for r in rows:
        by_key.setdefault((r["provider"], r["model"]), []).append(r)
    out = []
    for (prov, model), obs in by_key.items():
        obs.sort(key=lambda r: r["date"])
        for prev, cur in zip(obs, obs[1:]):
            if (cur["input"], cur["output"]) == (prev["input"], prev["output"]):
                continue
            direction = "up" if (cur["input"], cur["output"]) > (prev["input"], prev["output"]) else "down"
            out.append(
                {
                    "source": source,
                    "date": cur["date"],
                    "prev_date": prev["date"],
                    "provider": prov,
                    "model": model,
                    "old_input": prev["input"],
                    "old_output": prev["output"],
                    "new_input": cur["input"],
                    "new_output": cur["output"],
                    "pct_change_input": 100 * (cur["input"] - prev["input"]) / prev["input"]
                    if prev["input"]
                    else "",
                    "direction": direction,
                }
            )
    return out


def write_csv(path: pathlib.Path, rows: list) -> None:
    if not rows:
        print(f"no rows for {path.name}")
        return
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {path.name}: {len(rows)} rows")


def main() -> None:
    genai_rows = build_genai()
    aicost_rows = build_aicost()
    print(f"genai observations: {len(genai_rows)}, aicost observations: {len(aicost_rows)}")

    write_csv(OUT / "price_intervals_genai.csv", intervals(genai_rows))
    write_csv(OUT / "price_intervals_aicost.csv", intervals(aicost_rows))

    all_events = events(genai_rows, "genai") + events(aicost_rows, "aicostbudget")
    all_events.sort(key=lambda r: r["date"])
    write_csv(OUT / "price_events.csv", all_events)

    ups = [e for e in all_events if e["direction"] == "up"]
    print(f"price-change events: {len(all_events)} total, {len(ups)} upward")
    # quick histogram of upward moves by provider
    by_prov: dict = {}
    for e in ups:
        by_prov[e["provider"]] = by_prov.get(e["provider"], 0) + 1
    print("upward by provider:", dict(sorted(by_prov.items(), key=lambda kv: -kv[1])))


if __name__ == "__main__":
    main()
