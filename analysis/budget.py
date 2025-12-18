def calculate_category_spending(df):
    """
    Calculate total spending per category.
    """
    return df.groupby("category")["amount"].sum()


def budget_analysis(df, budget_limits):
    """
    Compare category spending with budget limits.

    Parameters:
    - df: expense dataframe
    - budget_limits: dictionary like {"Food": 3000, "Travel": 2000}

    Returns:
    A dictionary with budget feedback per category.
    """
    spending = calculate_category_spending(df)
    analysis_result = {}

    for category, budget in budget_limits.items():
        spent = spending.get(category, 0)
        difference = spent - budget

        analysis_result[category] = {
            "spent": spent,
            "budget": budget,
            "difference": abs(difference),
            "status": "Overbudget" if difference > 0 else "Underbudget"
        }

    return analysis_result
