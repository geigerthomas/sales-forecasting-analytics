Sales Forecast (Time Series Analysis)

    Project Overview:
        This project implements a time series forecasting workflow to predict future monthly sales based on historical transactional data.

    Goal:
        Forecast monthly revenue to support business planning and decision-making.

    Tech Stack:
        - Python  
        - SQL (SQLite)  
        - Git  

    Data Model:
        Source data:
            - vw_kpi_monthly  
            - vw_monthly_sales_ts  

        Analytical outputs:
            - baseline forecast  
            - trend + seasonality forecast  

    Pipeline:
        1. Aggregate transactional data by month  
        2. Build time series dataset  
        3. Create baseline forecasts (naive, moving average)  
        4. Train regression model with trend and seasonality  
        5. Generate future predictions  
        6. Interpret business impact  

    Key Business Insights:
        - Sales show strong seasonal fluctuations.  
        - Simple baseline forecasts are insufficient for realistic planning.  
        - Trend + seasonality models provide more stable predictions.  

    Recommendations:
        - Align inventory and staffing with seasonal demand.  
        - Time marketing campaigns according to high-revenue months.  
        - Use forecast deviations as early warning signals.  

    How to run:
        python python/00_test_db.py
        python python/01_apply_sql.py
        python python/03_baseline_forecast.py
        python python/04_trend_seasonality_forecast.py

    Project Structure:
        project-03-sales-forecast/
        │
        ├── data/
        │   └── processed/
        ├── python/
        ├── sql/
        └── README.md

    What this project demonstrates:
        - time series aggregation
        - baseline forecasting
        - regression-based forecasting
        - seasonality modeling
        - business-oriented interpretation

    Next Steps:
        - add forecast evaluation (MAE, RMSE)
        - build interactive dashboard
        - implement automated monthly refresh