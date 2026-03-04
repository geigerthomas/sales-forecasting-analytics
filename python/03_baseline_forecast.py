import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "processed" / "profitability.sqlite"


conn = sqlite3.connect(DB_PATH)
df = pd.read_sql_query("""
SELECT order_month, revenue_net
FROM vw_monthly_sales_ts
ORDER BY order_month;
""", conn)
conn.close()

df["order_month"] = pd.to_datetime(df["order_month"])
df = df.set_index("order_month")


last_value = df["revenue_net"].iloc[-1]

forecast_naive = pd.Series(
    [last_value] * 6,
    index=pd.date_range(
        start=df.index.max() + pd.offsets.MonthBegin(1),
        periods=6,
        freq="MS"
    )
)


ma_window = 3
ma_value = df["revenue_net"].tail(ma_window).mean()

forecast_ma = pd.Series(
    [ma_value] * 6,
    index=forecast_naive.index
)


result = pd.DataFrame({
    "actual_revenue": df["revenue_net"],
    "forecast_naive": pd.concat([pd.Series([None]*len(df), index=df.index), forecast_naive]),
    "forecast_moving_avg": pd.concat([pd.Series([None]*len(df), index=df.index), forecast_ma])
})

print("=== Historical & Forecast (Revenue Net) ===")
print(result.tail(12))