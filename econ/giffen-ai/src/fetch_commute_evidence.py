"""Explicitly identified public sources; no credentials or restricted data."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    ("hk_table21s.csv", "https://www.td.gov.hk/datagovhk_tis/mttd-csv/en/table21s_eng.csv", "csv"),
    ("hamilton2025.pdf", "https://accessecon.com/Pubs/EB/2025/Volume45/EB-25-V45-I1-P6.pdf", "pdf"),
    ("brough_freedman_phillips_working.pdf", "https://raw.githubusercontent.com/dphill12/Papers-by-David-C-Phillips/main/BroughFreedmanPhillips_Manuscript.pdf", "pdf"),
]


def main():
    directory = ROOT / "data/raw/commute"
    directory.mkdir(parents=True, exist_ok=True)
    manifest = []
    for name, url, kind in SOURCES:
        entry = dict(file=name, url=url, retrieved_utc=datetime.now(timezone.utc).isoformat())
        try:
            with urlopen(Request(url, headers={"User-Agent": "Research-source-audit/1.0"}), timeout=45) as response:
                payload = response.read()
                entry.update(http_status=response.status, content_type=response.headers.get("Content-Type"))
            if kind == "pdf" and not payload.startswith(b"%PDF-"):
                raise ValueError("Response is not a PDF; refusing to save it as one")
            if kind == "csv":
                text = payload.decode("utf-8-sig")
                if '<html' in text[:500].lower() or ',' not in text:
                    raise ValueError("Response does not look like CSV")
            (directory / name).write_bytes(payload)
            entry.update(status="downloaded", bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
        except Exception as exc:
            entry.update(status="failed", error=str(exc))
        manifest.append(entry)
        print(json.dumps(entry))
    (directory / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    if any(row['status'] != 'downloaded' for row in manifest):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
