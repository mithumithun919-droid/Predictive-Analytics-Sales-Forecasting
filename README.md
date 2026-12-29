# Thiranex Internship Task 03 — Predictive Analytics

A complete educational retail sales forecasting project using synthetic monthly historical data.

## Deliverables
- `data/retail_sales_raw.csv` — raw data with seeded data-quality issues
- `data/retail_sales_cleaned.csv` — cleaned monthly observations
- `outputs/sales_forecast_2026.csv` — next 12 months of forecasts
- `outputs/holdout_predictions.csv` — last-12-month test predictions
- `outputs/model_metrics.json` — evaluation metrics
- `src/forecast_sales.py` — reproducible forecasting script
- `Predictive_Analytics_Dashboard.html` — interactive offline dashboard
- `Predictive_Analytics_Project_Report.pdf` — project report
- `visuals/` — historical, forecast and evaluation charts
- `powerbi_theme/` and `PowerBI_Setup.md` — Power BI supporting resources

## Results
- Clean observations: 120
- Forecast horizon: 12 months
- Model: linear regression with trend and Fourier seasonality
- Holdout MAPE: 3.31%
- Holdout MAE: ₹47,047
- Holdout RMSE: ₹59,971

## Run
```bash
pip install pandas numpy scikit-learn matplotlib
python src/forecast_sales.py
```

## Dashboard
Open `Predictive_Analytics_Dashboard.html` in a modern browser.

## Power BI
Import the cleaned historical data and forecast CSV. Apply the JSON theme and follow `PowerBI_Setup.md`. A native PBIX must be created and saved in Power BI Desktop.

## Data notice
All data is synthetic and for educational demonstration only. It is not actual Thiranex or customer/company data.
