import pandas as pd


def validate_mandatory_fields(df: pd.DataFrame, schema: dict) -> pd.DataFrame:

    for col, rules in schema.items():

        nullable = rules["nullable"]
    
        if not nullable:
            invalid = df[col].isna()
            
        else:
            continue
    
        df.loc[invalid, "completeness_issues"] = (
            df.loc[invalid, "completeness_issues"] + col + ","
        )

    return df


def validate_revenue_currency(df: pd.DataFrame) -> pd.DataFrame:

    revenue_col = "REVENUE"
    currency_col = "unit_REVENUE"
    
    mask = df[revenue_col].isna() ^ df[currency_col].isna()

    # identify which column is missing
    missing_revenue = mask & df[revenue_col].isna()
    missing_units = mask & df[currency_col].isna()

    df.loc[missing_revenue, "completeness_issues"] += revenue_col + ","
    df.loc[missing_units, "completeness_issues"] += currency_col + ","
    
    return df

def validate_completeness(df: pd.DataFrame, schema: dict) -> pd.DataFrame:

    df["completeness_issues"] = "" # initialize the column to store completeness issues
    df = validate_mandatory_fields(df, schema)
    df = validate_revenue_currency(df)
    print("Validated Completeness. Issues found:", df[df["completeness_issues"]!= ""].shape[0])
    return df