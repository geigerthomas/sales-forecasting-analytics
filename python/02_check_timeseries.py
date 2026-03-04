import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "processed" / "profitability.sqlite"

conn = sqlite3.connect(DB_PATH)

df = pd.read_sql_query("""
SELECT * FROM vw_monthly_sales_ts;
""", conn)

conn.close()
print(df.head(12).to_string(index=False))