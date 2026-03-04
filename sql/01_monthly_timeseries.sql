DROP VIEW IF EXISTS vw_monthly_sales_ts;

CREATE VIEW vw_monthly_sales_ts AS
SELECT
  order_month,
  orders,
  revenue_net,
  gross_profit,
  margin_pct
FROM vw_kpi_monthly
ORDER BY order_month;