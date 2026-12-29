import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

df = pd.read_csv("data/retail_sales_cleaned.csv", parse_dates=["Date"]).sort_values("Date")
def make_features(dates, idx, promo):
    dates = pd.DatetimeIndex(dates)
    m = dates.month.to_numpy()
    return pd.DataFrame({
        "trend": np.asarray(idx),
        "sin1": np.sin(2*np.pi*m/12), "cos1": np.cos(2*np.pi*m/12),
        "sin2": np.sin(4*np.pi*m/12), "cos2": np.cos(4*np.pi*m/12),
        "promo": np.asarray(promo)
    })

y = df["Sales_INR"].to_numpy()
X = make_features(df["Date"], np.arange(len(df)), df["Promotion_Flag"])
split = len(df)-12
model = LinearRegression().fit(X.iloc[:split], y[:split])
test_pred = model.predict(X.iloc[split:])
actual = y[split:]
mae = mean_absolute_error(actual, test_pred)
rmse = mean_squared_error(actual, test_pred)**0.5
mape = np.mean(np.abs((actual-test_pred)/actual))*100
print({"MAE": mae, "RMSE": rmse, "MAPE_percent": mape})

model.fit(X, y)
future_dates = pd.date_range(df["Date"].max()+pd.offsets.MonthBegin(1), periods=12, freq="MS")
future_X = make_features(future_dates, np.arange(len(df),len(df)+12),
                         np.repeat(df["Promotion_Flag"].mean(),12))
future = model.predict(future_X).clip(0)
pd.DataFrame({"Date":future_dates, "Forecast_Sales_INR":future}).to_csv(
    "outputs/sales_forecast_2026.csv", index=False)
