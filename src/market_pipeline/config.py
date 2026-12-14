"""Pipeline configuration read from environment variables."""

import os
from pathlib import Path

DATA_DIR = Path(os.environ.get("MARKET_DATA_DIR", "data"))
RAW_DIR = DATA_DIR / "raw"
WAREHOUSE_URL = os.environ.get("WAREHOUSE_URL", "")
