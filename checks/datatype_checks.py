import pandas as pd

def validate_datatype(df: pd.DataFrame, schema: dict) -> pd.DataFrame:
    """
    Validate the datatype of each column in the DataFrame against the provided schema.

    Args:
        df (pd.DataFrame): The DataFrame to validate.
        schema (dict): A dictionary containing column names as keys and their rules as values.

    Returns:
        pd.DataFrame: The DataFrame with an updated "datatype_issues" column indicating any datatype issues found.
    """
    
    df["datatype_issues"] = "" # initialize the column to store datatype issues
    for col, rules in schema.items():
        dtype = rules["dtype"]

        if dtype in ["int64", "float64"]:
            converted = pd.to_numeric(df[col], errors="coerce")
            
        elif dtype == "date":
            converted = pd.to_datetime(
                df[col],
                format=rules.get("format"),
                errors="coerce"
            )
        elif dtype == "string":
            converted = df[col].astype("string")
        else:
            continue
    
        # rows where conversion failed ignoring the already nulls
        invalid = converted.isna() & df[col].notna()
    
        
        df.loc[invalid, "datatype_issues"] = (
            df.loc[invalid, "datatype_issues"]+ col + ","
        )

    print(
        f"Validated Datatype. Issues found: {(df['datatype_issues'] != '').sum()}"
    )
    return df
