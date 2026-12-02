'''
Should define:
- Project root directory.
- Raw data directory.
- Processed data directory.
- FDA file delimiter.
- Mapping between descriptive table names and FDA filename prefixes.
'''
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
FDA_DELIMITER = "$"
TABLE_PREFIXES: dict[str, str] = {
    "demographics": "DEMO",
    "drug": "DRUG",
    "indications": "INDI",
    "outcomes": "OUTC",
    "reactions": "REAC",
    "reporters": "RPSR",
    "therapy": "THER",
}