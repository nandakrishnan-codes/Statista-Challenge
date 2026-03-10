import pandas as pd

def validate_uniqueness(df: pd.DataFrame) -> pd.DataFrame:
    """
    Checks for duplicate records based on the combination of 'timevalue' and 'providerkey'.

    Args:
        df (pd.DataFrame): The input DataFrame to check for duplicates.
    Returns:
        pd.DataFrame: The DataFrame with an updated 'redundancy_issues' column
    """

    col = "timevalue"
    duplicate_company_record_issue = df.duplicated(
        subset=["timevalue", "providerkey"],
        keep=False # Marks all duplicates as True, including the first occurrence
    )

    df.loc[duplicate_company_record_issue, "redundancy_issues"] = (
            df.loc[duplicate_company_record_issue, "redundancy_issues"]+ col + ","
        )
    
    return df

def validate_repeated_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """
    Check for repeated revenue values for the same providerkey and marks as redundant as its assumed to be strange

    Args:
        df (pd.DataFrame): The input DataFrame to check for repeated revenue values.
    Returns:
        pd.DataFrame: The DataFrame with an updated 'redundancy_issues' column

    """
    groupby_col = "providerkey"
    groupby_val="REVENUE"
    # group by providerkey and check if there are any non-null revenue values that are duplicated
    df[groupby_col] = df[groupby_col].fillna("__missing__")
    revenue_repeated = df.groupby(groupby_col)[groupby_val].transform(
        lambda x: x.notna() & x.duplicated(keep=False)
    )

    df.loc[revenue_repeated, "redundancy_issues"] = (
            df.loc[revenue_repeated, "redundancy_issues"]+ groupby_val + ","
        )
    return df

def validate_redundancy(df: pd.DataFrame) -> pd.DataFrame:
    """
    Validates redundancy issues in the DataFrame as follows:
    1. Checks for duplicate records based on the combination of 'timevalue' and 'providerkey'.
    2. Checks for repeated revenue values for the same provider
    """
    
    df["redundancy_issues"] = "" # initialize the column to store redundancy issues
    df = validate_uniqueness(df)
    df = validate_repeated_revenue(df)
    print(
        f"Validated Redundancy. Issues found: {(df['redundancy_issues'] != '').sum()}"
    )
    return df