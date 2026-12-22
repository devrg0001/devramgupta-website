"""Compatibility entry point for audited aggregate extraction.

The original matcher backfilled current prices, mixed direct-provider prices
with OpenRouter volumes, and mistook rolling-month records for daily data.
It has been retired. No historical price/quantity panel is claimed.
"""
from estimate import main

if __name__ == "__main__":
    main()
