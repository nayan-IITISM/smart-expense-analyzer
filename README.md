# Smart Expense Analyzer Dashboard 📊

## Overview
Smart Expense Analyzer is a Python-based interactive dashboard that helps users
analyze their expenses in a structured and meaningful way. The application
tracks expenses at item and category level, performs time-based comparisons,
provides budget feedback, and estimates future expenses based on historical data.

This project demonstrates practical use of Python for data analysis,
visualization, and basic forecasting.

---

## Features
- Item-wise expense analysis
- Daily, weekly, monthly, and yearly expense comparison
- Category-wise budget analysis (overbudget / underbudget)
- Future expense estimation using moving average
- Interactive dashboard built using Streamlit

---
## Dashboard Preview

### Item-wise Expense Analysis
![Dashboard Overview](screenshots/dashboard_overview.png)

### Time-based Expense Comparison
![Time Analysis](screenshots/time_analysis.png)

### Budget Feedback & Forecast
![Budget Forecast](screenshots/budget_forecast.png)


## Project Structure
smart-expense-analyzer/
├── app.py
├── requirements.txt
├── README.md
├── data/
│ └── expenses.csv
└── analysis/
├── aggregator.py
├── budget.py
└── forecast.py
## Technologies Used
- Python
- Pandas
- Streamlit
- Matplotlib
- Git & GitHub

---

## How the Project Works
1. Expense data is stored in a CSV file with date, category, item, and amount.
2. Aggregation logic processes expenses on daily, weekly, monthly, and yearly basis.
3. Budget logic compares actual spending with predefined limits.
4. Forecasting logic estimates future expenses using historical trends.
5. Streamlit displays all insights through charts and feedback messages.

---

## How to Run the Project

### Step 1: Clone the Repository
```bash
git clone https://github.com/nayan-IITISM/smart-expense-analyzer.git
cd smart-expense-analyzer
### Step 2: Install Dependencies
pip install -r requirements.txt

Step 3: Run the Dashboard
streamlit run app.py


The dashboard will open in your browser at:

http://localhost:8501
Sample Dataset

The project includes a realistic one-week expense dataset containing:

Daily common expenses (food, travel)

Occasional expenses (shopping, entertainment)

Category and item-level tracking

This helps simulate real-world spending behavior.
Author

Nayan Kumar Choudhary
B.Tech (Computer Science & Mining Engineering)
IIT (ISM) Dhanbad

