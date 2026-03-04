import sqlite3
from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression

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


df["t"] = range(len(df))               
df["month"] = df.index.month             
df = pd.get_dummies(df, columns=["month"], drop_first=True)

X = df.drop(columns=["revenue_net"])
y = df["revenue_net"]


model = LinearRegression()
model.fit(X, y)


future_periods = 6
future_index = pd.date_range(
    start=df.index.max() + pd.offsets.MonthBegin(1),
    periods=future_periods,
    freq="MS"
)

future_df = pd.DataFrame(index=future_index)
future_df["t"] = range(len(df), len(df) + future_periods)
future_df["month"] = future_df.index.month
future_df = pd.get_dummies(future_df, columns=["month"], drop_first=True)


future_df = future_df.reindex(columns=X.columns, fill_value=0)

forecast_values = model.predict(future_df)

forecast = pd.DataFrame({
    "forecast_trend_seasonality": forecast_values
}, index=future_index)


result = pd.concat([
    df[["revenue_net"]],
    forecast
], axis=0)

print("=== Trend + Seasonality Forecast ===")
print(result.tail(12))