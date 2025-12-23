from flask import Flask, render_template, render_template_string, request, url_for, redirect, flash
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import io
import base64
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
from urllib.parse import urlencode  # Import urlencode here
from flask import request
import os



# Initialize Flask App
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'  # Replace with a strong key for session management
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'  # SQLite database for user data
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Define the User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

# Home Route
@app.route("/")
def home():
    return render_template("index.html")

# Login Route
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    # Get email and password from query parameters if available
    email_prefill = request.args.get('email', '')
    password_prefill = request.args.get('password', '')

    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        # Check if user exists
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            # User is authenticated, redirect to home or dashboard
            return redirect(url_for('home'))
        else:
            error = "Invalid email or password."

    return render_template("login.html", error=error, email_prefill=email_prefill, password_prefill=password_prefill)

# Signup Route
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        
        # Check if user already exists
        if User.query.filter_by(email=email).first():
            flash("Email is already registered.", "danger")
            return redirect(url_for('signup'))
        else:
            # Hash the password before saving
            hashed_password = generate_password_hash(password)
            new_user = User(name=name, email=email, password=hashed_password)
            db.session.add(new_user)
            db.session.commit()
            flash("Account created successfully! Please log in.", 'success')

            # Redirect to login with email and password in query
            query = urlencode({'email': email, 'password': password})
            return redirect(url_for('login') + f'?{query}')
    
    return render_template("signup.html")

# Reviews Route
@app.route('/upload_pdf', methods=['POST'])
def upload_pdf():
    pdf = request.files['pdf_file']
    if pdf and pdf.filename.endswith('.pdf'):
        filepath = os.path.join('uploads', pdf.filename)
        pdf.save(filepath)
        # You can now extract data or store the PDF
        return "PDF uploaded successfully!"
    return "Invalid file format."

# About Route
@app.route("/about")
def about():
    return render_template_string("""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>About Us - Predict Sales</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    background: linear-gradient(135deg, #74ebd5, #ACB6E5);
                    height: 100vh;
                    margin: 0;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                }

                .container {
                    background-color: white;
                    padding: 40px;
                    border-radius: 12px;
                    box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
                    text-align: center;
                    width: 300px;
                }

                h1 {
                    margin-bottom: 24px;
                    color: #333;
                }

                p {
                    font-size: 14px;
                    margin-bottom: 20px;
                    color: #333;
                    line-height: 1.6;
                }

                .contact-info {
                    font-size: 14px;
                    margin-top: 20px;
                    color: #555;
                }

                a {
                    color: #4CAF50;
                    text-decoration: none;
                }

                a:hover {
                    text-decoration: underline;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>About Us</h1>
                <p>Welcome to the <strong>Sales Prediction App</strong> – your tool for forecasting future sales based on historical data trends.</p>
                <div class="contact-info">
                    <p><strong>Created by:</strong> Suhash V</p>
                    <p><strong>Email:</strong> <a href="mailto:suhash@example.com">suhash@example.com</a></p>
                    <p><strong>Phone:</strong> +91-98765-43210</p>
                </div>
                <p><a href="/">← Go back to Home</a></p>
            </div>
        </body>
        </html>
    """)


# Future Sales Route
@app.route("/future_sales", methods=["GET", "POST"])
def future_sales():
    if request.method == "POST":
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")

        if not start_date or not end_date:
            return "Please select valid dates!", 400

        # Generate future dates and dummy sales predictions
        future_dates = pd.date_range(start=start_date, end=end_date).strftime("%Y-%m-%d").tolist()
        predicted_sales = np.random.randint(500, 2000, size=len(future_dates))  # Replace with ML model predictions

        predictions = list(zip(future_dates, predicted_sales))

        return render_template("future_sales.html", start=start_date, end=end_date, predictions=predictions)
    
    return render_template("future_sales.html")

# Generate Graph Route
@app.route("/generate_graph")
def generate_graph():
    start_date = request.args.get("start")
    end_date = request.args.get("end")

    if not start_date or not end_date:
        return "Invalid date selection!", 400

    future_dates = pd.date_range(start=start_date, end=end_date).strftime("%Y-%m-%d").tolist()
    predicted_sales = np.random.randint(500, 2000, size=len(future_dates))

    # Plot the graph
    plt.figure(figsize=(10, 5))
    plt.plot(future_dates, predicted_sales, marker="o", linestyle="-", color="b", label="Predicted Sales")
    plt.xlabel("Date")
    plt.ylabel("Sales ($)")
    plt.title("Future Sales Prediction")
    plt.xticks(rotation=45)
    plt.legend()
    plt.grid()

    # Save graph as image in memory
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    graph_url = base64.b64encode(buf.getvalue()).decode()

    return render_template("graph.html", graph_url=graph_url)

# Review Analysis Route
@app.route("/review", methods=["POST"])
def review():
    # Get the sales data from the form
    sales_data = request.form['sales']
    
    # Debug: print raw sales data to check if it's being passed correctly
    print(f"Raw Sales Data: {sales_data}")
    
    if not sales_data:
        return "Please provide sales data in the correct format (comma-separated numbers)."

    # Split the sales data into a list of floats
    try:
        sales = list(map(float, sales_data.split(',')))
    except ValueError:
        return "Invalid input. Please provide numeric values for sales data."
    
    # Debug: print the sales list to see if it's correctly converted
    print(f"Sales List: {sales}")

    # Calculate the average
    if len(sales) == 0:
        return "No sales data provided."

    average = round(sum(sales) / len(sales), 2)
    
    # Debug: print the calculated average
    print(f"Calculated Average: {average}")

    # Check sales trend and provide feedback
    if sales == sorted(sales, reverse=True):
        detailed = ("📉 The sales are consistently decreasing. "
                    "This may indicate market saturation, seasonal trends, or reduced customer interest. "
                    "Consider launching promotions or evaluating product relevance.")
    elif sales == sorted(sales):
        detailed = ("📈 The sales are steadily increasing. "
                    "This is a positive indicator of customer engagement or market growth. "
                    "You may consider increasing inventory or scaling your marketing efforts.")
    else:
        detailed = ("🔄 The sales trend is inconsistent. "
                    "This may be due to external disruptions, inconsistent marketing, or unstable demand. "
                    "A deeper analysis with external factors and competitor data is recommended.")

    # Render the review page with the calculated average and insights
    return render_template("review.html", average_sales=average, detailed_review=detailed)

# Create Database Tables
with app.app_context():
    db.create_all()  # Create the database tables if they don't exist

if __name__ == "__main__":
    app.run(debug=True)