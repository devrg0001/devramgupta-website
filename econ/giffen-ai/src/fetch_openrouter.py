"""Fetch public OpenRouter rankings/usage data + current model pricing.

Sources (no API key required):
  - /api/frontend/v1/rankings/model-rankings-chart : weekly tokens, top models, 53 weeks
  - /api/frontend/v1/rankings/models?view=..&metric=.. : recent daily panels (day/week/month)
      metrics: tokens, spend, requests
  - /api/v1/models : current posted pricing for every model

Writes raw JSON into data/raw/openrouter/.
"""
import json
import pathlib
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw" / "openrouter"
OUT.mkdir(parents=True, exist_ok=True)

BASE = "https://openrouter.ai"
UA = {"User-Agent": "Mozilla/5.0 (research; giffen-ai-study)", "Accept": "application/json"}

TARGETS = [
    ("model_rankings_chart.json", "/api/frontend/v1/rankings/model-rankings-chart"),
    ("models_day_tokens.json", "/api/frontend/v1/rankings/models?view=day&metric=tokens"),
    ("models_week_tokens.json", "/api/frontend/v1/rankings/models?view=week&metric=tokens"),
    ("models_month_tokens.json", "/api/frontend/v1/rankings/models?view=month&metric=tokens"),
    ("models_month_spend.json", "/api/frontend/v1/rankings/models?view=month&metric=spend"),
    ("models_month_requests.json", "/api/frontend/v1/rankings/models?view=month&metric=requests"),
    ("models_catalog.json", "/api/v1/models"),
]


def fetch(path: str) -> dict:
    url = BASE + path
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    for fname, path in TARGETS:
        dest = OUT / fname
        if dest.exists():
            print(f"skip (cached): {fname}")
            continue
        for attempt in range(3):
            try:
                data = fetch(path)
                dest.write_text(json.dumps(data))
                print(f"fetched: {fname} ({dest.stat().st_size:,} bytes)")
                break
            except Exception as exc:  # noqa: BLE001
                print(f"  retry {attempt + 1} for {fname}: {exc}")
                time.sleep(3 * (attempt + 1))
        else:
            raise SystemExit(f"failed to fetch {path}")
        time.sleep(1.0)
    print("done")


if __name__ == "__main__":
    main()
