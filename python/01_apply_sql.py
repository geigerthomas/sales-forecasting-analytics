import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "processed" / "profitability.sqlite"
SQL_PATH = ROOT / "sql" / "01_monthly_timeseries.sql"

conn = sqlite3.connect(DB_PATH)
try:
    conn.executescript(SQL_PATH.read_text(encoding="utf-8"))
    conn.commit()
    print("✅ Created view: vw_monthly_sales_ts")
finally:
    conn.close()