# Power BI setup
1. Import `data/retail_sales_cleaned.csv` and `outputs/sales_forecast_2026.csv`.
2. Set Date columns to Date and sales/forecast columns to Decimal Number or Currency.
3. Apply `powerbi_theme/Thiranex_Forecasting_Theme.json` using View > Themes > Browse for themes.
4. Create a line chart with Date and Sales_INR for historical trend.
5. Create a forecast line chart using historical Sales_INR and Forecast_Sales_INR; use separate series or a combined appended table.
6. Add KPI cards for total historical sales, average monthly sales, total orders and total forecast.
7. Add a model evaluation page using `outputs/holdout_predictions.csv` and display MAE, RMSE and MAPE from `outputs/model_metrics.json`.
8. Add date slicers and a monthly trend breakdown.

The supplied project contains Power BI-ready data, theme and DAX measures. A native PBIX must be created and saved in Power BI Desktop.
