import streamlit as st
import pandas as pd

from analysis.aggregator import (
    load_data,
    daily_expense,
    weekly_expense,
    monthly_expense,
    yearly_expense,
    item_wise_expense
)
from analysis.budget import budget_analysis
from analysis.forecast import estimate_next_period


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Expense Analyzer",
    layout="wide"
)

st.title("📊 Smart Expense Analyzer Dashboard")


# ---------------- LOAD DATA ----------------
df = load_data("data/expenses.csv")


# ---------------- ITEM-WISE ANALYSIS ----------------
st.header("🔹 Item-wise Expense Analysis")
item_summary = item_wise_expense(df)
st.bar_chart(item_summary)


# ---------------- TIME-BASED COMPARISON ----------------
st.header("🔹 Expense Comparison Over Time")

time_option = st.selectbox(
    "Select comparison type",
    ["Daily", "Weekly", "Monthly", "Yearly"]
)

if time_option == "Daily":
    comparison_data = daily_expense(df)
elif time_option == "Weekly":
    comparison_data = weekly_expense(df)
elif time_option == "Monthly":
    comparison_data = monthly_expense(df)
else:
    comparison_data = yearly_expense(df)

st.line_chart(comparison_data)


# ---------------- BUDGET FEEDBACK ----------------
st.header("🔹 Budget Feedback")

budget_limits = {
    "Food": 3000,
    "Travel": 2000,
    "Entertainment": 1500,
    "Shopping": 2000
}

budget_result = budget_analysis(df, budget_limits)

for category, result in budget_result.items():
    if result["status"] == "Overbudget":
        st.error(
            f"{category}: Spent ₹{result['spent']} (Overbudget by ₹{result['difference']})"
        )
    else:
        st.success(
            f"{category}: Spent ₹{result['spent']} (Underbudget by ₹{result['difference']})"
        )


# ---------------- FUTURE EXPENSE ESTIMATION ----------------
st.header("🔹 Future Expense Estimation")

monthly_data = monthly_expense(df)
estimated_next_month = estimate_next_period(monthly_data)

st.info(
    f"📈 Estimated expense for next month: ₹{int(estimated_next_month)}"
)
