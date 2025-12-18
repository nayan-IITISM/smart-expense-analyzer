def estimate_next_period(expense_series, periods=3):
    """
    Estimate future expense using moving average.

    Parameters:
    - expense_series: pandas Series of expenses
    - periods: number of recent periods to consider

    Returns:
    Estimated expense value.
    """
    if len(expense_series) == 0:
        return 0

    if len(expense_series) < periods:
        return expense_series.mean()

    return expense_series.tail(periods).mean()
