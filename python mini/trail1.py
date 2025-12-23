import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import webbrowser

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Load the dataset (Ensure 'sales_data.csv' is in the same folder)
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

# Predict future sales
future_dates = pd.DataFrame({"Day": [10, 20, 30], "Month": [3, 3, 3], "Year": [2025, 2025, 2025]})
future_sales = model.predict(future_dates)

# Generate a sales forecast graph
plt.figure(figsize=(10, 5))
plt.scatter(df["Date"], df["Sales"], label="Actual Sales", color="blue", alpha=0.7)

# Fix: Use X_train for valid predictions in the graph
plt.plot(df["Date"], model.predict(X), label="Predicted Sales", color="red", linestyle="dashed")

plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.title("Sales Forecasting")
plt.grid(True)
plt.savefig("sales_forecast.png", dpi=300, bbox_inches="tight")  # Save the figure
plt.close()  # Close the plot to avoid display issues

# Create an enhanced HTML report
html_content = f"""
<html>
<head>
    <title>Sales Forecasting Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            text-align: center;
            padding: 20px;
        }}
        .container {{
            max-width: 800px;
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
            margin: auto;
        }}
        h1 {{
            color: #333;
        }}
        p {{
            font-size: 18px;
            color: #666;
        }}
        .results {{
            background: #eee;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 10px;
            text-align: center;
        }}
        th {{
            background-color: #007BFF;
            color: white;
        }}
        img {{
            width: 100%;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
            margin-top: 20px;
        }}
    </style>
</head>
<body>

<div class="container">
    <h1>📊 Sales Forecasting Report</h1>

    <div class="results">
        <p><b>Mean Absolute Error (MAE):</b> {mae:.2f}</p>
        <p><b>Root Mean Squared Error (RMSE):</b> {rmse:.2f}</p>
    </div>

    <h2>📅 Future Sales Predictions</h2>
    <table>
        <tr>
            <th>Date</th>
            <th>Predicted Sales</th>
        </tr>
        <tr>
            <td>10th March 2025</td>
            <td>{future_sales[0]:.2f}</td>
        </tr>
        <tr>
            <td>20th March 2025</td>
            <td>{future_sales[1]:.2f}</td>
        </tr>
        <tr>
            <td>30th March 2025</td>
            <td>{future_sales[2]:.2f}</td>
        </tr>
    </table>

    <h2>📈 Sales Forecast Graph</h2>
    <img src="sales_forecast.png" alt="Sales Forecast Graph">
</div>

</body>
</html>
"""

# Save HTML file (Fix: Use UTF-8 encoding)
html_file = "sales_report.html"
with open(html_file, "w", encoding="utf-8") as file:
    file.write(html_content)

# Open the HTML report in Chrome
webbrowser.open(html_file)