import pandas as pd


def validate_range(df: pd.DataFrame, schema: dict) -> pd.DataFrame:
    """
    Validates the range of values in the DataFrame based on the provided schema.

    Args:
        df (pd.DataFrame): The DataFrame to validate.
        schema (dict): A dictionary containing the validation rules for each column.

    Returns:
        pd.DataFrame: The DataFrame with an additional column 'plausibility_issues'
    """

    for col, rules in schema.items():
        min_val = rules.get("min")

        if min_val is None:
            continue
        numeric_col = pd.to_numeric(df[col], errors="coerce")
        invalid = numeric_col < min_val

        df.loc[invalid, "plausibility_issues"] = (
            df.loc[invalid, "plausibility_issues"] + col + ","
        )

    return df


def validate_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """
    Checks for outliers in the REVENUE column using the IQR method, grouped by providerkey.

    Args:
        df (pd.DataFrame): The DataFrame to validate.
    Returns:
        pd.DataFrame: The DataFrame with an additional column 'plausibility_issues' indicating outliers in the REVENUE column.
    """

    value_col = "REVENUE"
    groupby_col = "providerkey"
    df[groupby_col] = df[groupby_col].fillna("__missing__")
    Q1 = df.groupby(groupby_col)[value_col].transform(
        lambda x: pd.to_numeric(x, errors="coerce").quantile(0.25)
    )
    Q3 = df.groupby(groupby_col)[value_col].transform(
        lambda x: pd.to_numeric(x, errors="coerce").quantile(0.75)
    )
    IQR = Q3 - Q1

    iqr_lower_bound = Q1 - 1.5 * IQR
    iqr_upper_bound = Q3 + 1.5 * IQR

    # Collecting revenues that are outside the IQR bounds
    numeric_revenue = pd.to_numeric(df[value_col], errors="coerce")
    invalid = (numeric_revenue < iqr_lower_bound) | (numeric_revenue > iqr_upper_bound)
    df.loc[invalid, "plausibility_issues"] = (
        df.loc[invalid, "plausibility_issues"] + value_col + ","
    )

    return df


def validate_fiscalenddate(df: pd.DataFrame) -> pd.DataFrame:
    """
    Checks the plausibility of the fiscal period end date by ensuring that the year in the fiscal end date as follows:
    1. Matches the year if present in the fiscalperiodend column with the timevalue column.
    2. The fiscal end date is a month-end date.

    Args:
        df (pd.DataFrame): The DataFrame to validate.
    Returns:
        pd.DataFrame: The DataFrame with an additional column 'plausibility_issues' indicating issues with the fiscalperiodend.
    """

    col = "fiscalperiodend"
    # If Date format has year, then extracts the year from it
    fiscalperiodend = pd.to_datetime(
        df[col], format="%d/%m/%Y", errors="coerce", dayfirst=True
    )

    # Year in fiscal end date is mismatched with timevalue year
    fiscal_year_mismatch = fiscalperiodend.dt.year.notna() & (
        fiscalperiodend.dt.year != df["timevalue"]
    )
    df.loc[fiscal_year_mismatch, "plausibility_issues"] = (
        df.loc[fiscal_year_mismatch, "plausibility_issues"] + col + ","
    )

    fiscalperiodend = pd.to_datetime(
        df[col], format="%d-%b", errors="coerce", dayfirst=True
    )
    # Date in fiscalperiodend is not month-end
    fiscal_issue_mask = (fiscalperiodend.notna()) & (~fiscalperiodend.dt.is_month_end)

    df.loc[fiscal_issue_mask, "plausibility_issues"] = (
        df.loc[fiscal_issue_mask, "plausibility_issues"] + col + ","
    )
    return df


def validate_plausibility(df: pd.DataFrame, schema: dict) -> pd.DataFrame:
    """
    Validates the plausibility of the data in the DataFrame as follows:
    1. Validates the range of values in the DataFrame based on the provided schema.
    2. Checks for outliers in the REVENUE column using the IQR method, grouped by providerkey.
    3. Checks the plausibility of the fiscal period end date
    """

    df["plausibility_issues"] = ""  # initialize the column to store plausibility issues
    df = validate_range(df, schema)
    df = validate_revenue(df)
    df = validate_fiscalenddate(df)
    print(
        f"Validated Plausibility. Issues found: {(df['plausibility_issues'] != '').sum()}"
    )
    return df
