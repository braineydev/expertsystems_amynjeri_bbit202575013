import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

# 1. Input Data Table
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [10000, 12000, 11500, 13000, 12500, 14000],
}
df = pd.DataFrame(data)

# Convert month to numeric index for regression
df["Month_Index"] = np.arange(1, len(df) + 1)

# 2. Model 1: Simple Average Forecast
average_forecast = df["Sales"].mean()

# 3. Model 2: Linear Regression Forecast
X = df[["Month_Index"]]
y = df["Sales"]
model = LinearRegression()
model.fit(X, y)

next_month_index = len(df) + 1
trend_forecast = model.predict([[next_month_index]])[0]

# 4. Output Results
print("Historical Sales Data:")
print(df)
print(f"\nForecast using Average: ${average_forecast:,.2f}")
print(f"Forecast using Trendline (Regression): ${trend_forecast:,.2f}")

# 5. Visualization
plt.figure(figsize=(8, 5))
plt.scatter(df["Month_Index"], df["Sales"], color="blue", label="Historical Sales")
plt.plot(df["Month_Index"], model.predict(X), color="green", label="Trendline")
plt.scatter(next_month_index, trend_forecast, color="red", label="Next Month Forecast")
plt.title("Sales Forecasting DSS")
plt.xlabel("Month Index")
plt.ylabel("Sales ($)")
plt.legend()
plt.grid(True)
plt.show()
