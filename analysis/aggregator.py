import pandas as pd

def load_data(csv_path):
    """
    Load expense data from CSV and convert date column.
    """
    df = pd.read_csv(csv_path)
    df["date"] = pd.to_datetime(df["date"])
    return df


def daily_expense(df):
    """
    Returns total expense per day.
    """
    return df.groupby("date")["amount"].sum()


def weekly_expense(df):
    """
    Returns total expense per week.
    """
    return df.groupby(df["date"].dt.to_period("W"))["amount"].sum()


def monthly_expense(df):
    """
    Returns total expense per month.
    """
    return df.groupby(df["date"].dt.to_period("M"))["amount"].sum()


def yearly_expense(df):
    """
    Returns total expense per year.
    """
    return df.groupby(df["date"].dt.year)["amount"].sum()


def item_wise_expense(df):
    """
    Returns total expense per item.
    """
    return df.groupby("item")["amount"].sum()
