import pandas as pd

def validate_mandatory_fields(df: pd.DataFrame, schema: dict) -> pd.DataFrame:
    """
    Checks for mandatory fields in the DataFrame based on the provided schema.
    Adds the names of columns with missing values to the "completeness_issues" column for each row.
    
    Args:
        df (pd.DataFrame): The DataFrame to be validated.
        schema (dict): A dictionary containing column names as keys and their rules as values.

    Returns:
        pd.DataFrame: The DataFrame with an updated "completeness_issues" column
    """
    for col, rules in schema.items():

        nullable = rules["nullable"]
    
        if nullable:
            continue
            
        invalid = df[col].isna()
    
        df.loc[invalid, "completeness_issues"] = (
            df.loc[invalid, "completeness_issues"] + col + ","
        )

    return df

def validate_revenue_currency(df: pd.DataFrame) -> pd.DataFrame:
    """
    Checks for the Revenue and its corresponding currency columns in the DataFrame.
    If one of the two columns is missing but not both, it adds the names of the missing columns to the 
    "completeness_issues" column for each row.
    
    Args:
        df (pd.DataFrame): The DataFrame to be validated.
    
    Returns:
        pd.DataFrame: The DataFrame with an updated "completeness_issues" column
    """
    revenue_col = "REVENUE"
    currency_col = "unit_REVENUE"
    
    # create a mask to identify rows where one of the two columns is missing but not both
    mask = df[revenue_col].isna() ^ df[currency_col].isna()

    # identify which column is missing
    missing_revenue = mask & df[revenue_col].isna()
    missing_units = mask & df[currency_col].isna()

    df.loc[missing_revenue, "completeness_issues"] += revenue_col + ","
    df.loc[missing_units, "completeness_issues"] += currency_col + ","
    
    return df

def validate_completeness(df: pd.DataFrame, schema: dict) -> pd.DataFrame:
    """
    Validates the completeness of the dataframe by checking teh following:
    1. Validating mandatory fields based on the provided schema.
    2. Validating the presence of both Revenue and its corresponding currency columns.
    """
    
    df["completeness_issues"] = "" # initialize the column to store completeness issues
    df = validate_mandatory_fields(df, schema)
    df = validate_revenue_currency(df)
    print(
        f"Validated Completeness. Issues found: {(df['completeness_issues'] != '').sum()}"
    )
    return df