"""Paths and settings shared by every pipeline step."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RAW = DATA / "raw"                # one CSV per day, as received from the source
REFERENCE = DATA / "reference"    # restaurants, delivery partners (slow-changing)
QUARANTINE = DATA / "quarantine"  # rows that failed quality checks (not committed)
MARTS = DATA / "marts"            # small analysis tables, refreshed every run
SQL = ROOT / "sql"
REPORTS = ROOT / "reports"

START_DATE = "2025-01-01"         # first day of history
DELIVERY_SLA_MIN = 40             # promise to customers: delivered within 40 minutes
CITIES = ["Pune", "Mumbai", "Bengaluru", "Hyderabad"]
