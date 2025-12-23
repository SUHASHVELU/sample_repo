import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Load the dataset
df = pd.read_csv("sales_data.csv", parse_dates=["Date"])
df["Date"] = pd.to_datetime(df["Date"])

# Extract features (Day, Month, Year)

df["Day"] = df["Date"].dt.day
df["Month"] = df["Date"].dt.month
df["Year"] = df["Date"].dt.year

# Features and target variable
X = df[["Day", "Month", "Year"]]
y = df["Sales"]

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print(f"Mean Absolute Error: {mae}")
print(f"Root Mean Squared Error: {rmse}")

# Predict future sales
future_dates = pd.DataFrame({"Day": [10, 20, 30], "Month": [3, 3, 3], "Year": [2025, 2025, 2025]})
future_sales = model.predict(future_dates)
print("Future Sales Predictions:", future_sales)

# Plot actual vs. predicted sales
plt.figure(figsize=(10, 5))
plt.scatter(df["Date"], df["Sales"], label="Actual Sales", color="blue")
plt.plot(df["Date"], model.predict(X), label="Predicted Sales", color="red")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.show()