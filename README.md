<div align="center">

# 📈 Predictive Analytics & Retail Sales Forecasting

### Thiranex Internship · Task 03

**Turning historical sales data into actionable forecasts**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Regression-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Analytics](https://img.shields.io/badge/Analytics-Forecasting-14B8A6?style=for-the-badge)
![Status](https://img.shields.io/badge/Project-Portfolio%20Demo-2563EB?style=for-the-badge)

</div>

---

## 🔎 Project Overview

This project demonstrates a complete predictive analytics workflow using historical monthly retail sales data. It covers data cleaning, feature engineering, regression-based forecasting, model evaluation, and visualization of future sales trends.

The model uses a time trend, recurring annual seasonality, and a promotion indicator to estimate monthly sales for the next 12 months.

> **Data transparency:** The dataset is synthetic and generated for educational and portfolio purposes. It is not real Thiranex business data or customer information.

## 🚀 Explore the Project

| Resource | Link |
|---|---|
| 🌐 Interactive forecasting dashboard | [Open Dashboard](Predictive_Analytics_Dashboard.html) |
| 📄 Full project report (PDF) | [View / Download Project Report](Predictive_Analytics_Project_Report.pdf) |
| 🧾 Project report (Markdown) | [Read Project Report](Project_Report.md) |
| 🧹 Data cleaning guide | [Power Query / Cleaning Guide](Power_Query_Guide.md) |
| 📊 Power BI setup guide | [Power BI Dashboard Instructions](PowerBI_Setup.md) |
| 📐 DAX measures | [View DAX Measures](DAX_Measures.txt) |

## 📊 Dashboard Preview

### Historical sales trend
![Historical sales trend](visuals/historical_sales_trend.png)

### 12-month sales forecast
![12-month sales forecast](visuals/sales_forecast_2026.png)

### Model evaluation
![Model evaluation](visuals/model_evaluation.png)

**[➡️ Launch the interactive dashboard](Predictive_Analytics_Dashboard.html)**

The dashboard includes historical sales, a 12-month forecast, model evaluation metrics, and a forecast table.

## 🎯 Project Objectives

- Clean and preprocess historical time-series data.
- Identify long-term trends and recurring seasonal patterns.
- Build a regression model to forecast future sales.
- Evaluate predictions using standard regression metrics.
- Visualize actual versus predicted sales and future forecasts.
- Prepare Power BI resources for an interactive business dashboard.

## 🧰 Tools & Technologies

| Technology | Purpose |
|---|---|
| Python | Forecasting workflow and analysis |
| Pandas & NumPy | Data cleaning and feature preparation |
| Scikit-learn | Linear regression and model evaluation |
| Matplotlib | Historical, forecast, and evaluation charts |
| HTML, CSS & JavaScript | Interactive browser dashboard |
| Power BI | Dashboard development resources |
| GitHub | Version control and project portfolio |

## 🗂️ Repository Structure

```text
Predictive-Analytics-Sales-Forecasting/
│
├── data/
│   ├── retail_sales_raw.csv
│   └── retail_sales_cleaned.csv
│
├── outputs/
│   ├── sales_forecast_2026.csv
│   ├── holdout_predictions.csv
│   └── model_metrics.json
│
├── src/
│   └── forecast_sales.py
│
├── visuals/
│   ├── historical_sales_trend.png
│   ├── sales_forecast_2026.png
│   └── model_evaluation.png
│
├── powerbi_theme/
│   └── Thiranex_Forecasting_Theme.json
│
├── Predictive_Analytics_Dashboard.html
├── Predictive_Analytics_Project_Report.pdf
├── PowerBI_Setup.md
├── DAX_Measures.txt
└── README.md
```

## 🧹 Data Cleaning & Preprocessing

The raw sample data contains intentionally introduced quality issues to demonstrate preprocessing.

Cleaning steps:
1. Remove duplicate monthly date records.
2. Convert the date column to a consistent date type.
3. Treat missing sales values as missing observations and interpolate them.
4. Treat non-positive sales values as invalid before interpolation.
5. Check numeric fields and ensure valid non-negative order and marketing-spend values.
6. Sort observations chronologically before modelling.

The cleaned dataset contains **120 monthly observations covering January 2016 to December 2025**.

## 🤖 Forecasting Methodology

A **Linear Regression** model is used with engineered time-series features:

- Time index to represent the long-term trend.
- Sine and cosine terms to represent annual seasonality.
- Promotion indicator as an additional explanatory feature.

### Model validation

The final 12 historical months are held out as a test set. The model is evaluated on this unseen period, then refitted using all historical observations to produce the next 12 monthly forecasts.

| Setting | Value |
|---|---|
| Model | Linear Regression |
| Historical frequency | Monthly |
| Training / test approach | Chronological holdout |
| Test period | Final 12 months |
| Forecast horizon | 12 months |
| Future promotion assumption | Historical average promotion rate |

## 📏 Model Evaluation

| Metric | Holdout result |
|---|---:|
| **MAE** | ₹47,047 |
| **RMSE** | ₹59,971 |
| **MAPE** | **3.31%** |

- **MAE** measures the average absolute prediction error.
- **RMSE** gives greater weight to larger prediction errors.
- **MAPE** expresses average absolute error as a percentage of actual sales.

These scores describe performance on this synthetic dataset's 12-month holdout period. They are not a guarantee of accuracy on real business data.

## 📁 Dataset Description

| File | Description |
|---|---|
| `data/retail_sales_raw.csv` | Original synthetic monthly records with seeded quality issues |
| `data/retail_sales_cleaned.csv` | Cleaned historical dataset |
| `outputs/holdout_predictions.csv` | Actual and predicted values for the test period |
| `outputs/sales_forecast_2026.csv` | 12-month forecast with approximate uncertainty bounds |
| `outputs/model_metrics.json` | Saved model evaluation metrics |

## 💻 Run the Python Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

Replace `YOUR-USERNAME` and `YOUR-REPOSITORY` with your GitHub details.

### 2. Install dependencies

```bash
pip install pandas numpy scikit-learn matplotlib
```

### 3. Run the forecasting script

```bash
python src/forecast_sales.py
```

The script reads the cleaned dataset, evaluates the model on the final 12 months, and generates a new 12-month forecast CSV.

## 📊 Power BI Resources

Power BI supporting resources are included:

- `powerbi_theme/Thiranex_Forecasting_Theme.json` — dark navy and teal theme.
- `DAX_Measures.txt` — suggested KPI measures.
- `PowerBI_Setup.md` — recommended dashboard pages and setup steps.

Suggested report pages:
1. **Sales Overview:** total historical sales, average monthly sales, orders, and monthly trend.
2. **Forecast Analysis:** historical sales compared with future forecast and forecast range.
3. **Model Evaluation:** actual versus predicted holdout values and MAE, RMSE, MAPE.

> **Power BI status:** This repository contains Power BI-ready datasets and supporting resources. A native `.pbix` report must be created and saved using Power BI Desktop; do not describe the HTML dashboard as a PBIX file.

## 💡 Business Interpretation

A sales forecast can support:
- Inventory and replenishment planning.
- Monthly sales target setting.
- Seasonal campaign planning.
- Budget and resource allocation.
- Early identification of changes in sales trends.

Forecasts should be reviewed alongside business knowledge and updated as new actual sales data becomes available.

## ⚠️ Limitations

- The dataset is synthetic and does not represent actual company performance.
- The model uses a simple regression approach with trend and seasonal terms.
- Future promotion activity is assumed to follow the historical average rate.
- The forecast does not include external drivers such as competitor activity, price changes, inflation, stock-outs, or economic conditions.
- Forecast intervals are approximate and based on holdout RMSE, not a formal probabilistic time-series model.
- Real-world deployment requires additional diagnostics, backtesting, and validation.

## 👤 Author

**[Your Name]**  
Data Analytics Intern · Thiranex Internship — Task 03

---

<div align="center">

### Thank you for visiting this project!

**If you find this project useful, please consider giving the repository a ⭐**

</div>
