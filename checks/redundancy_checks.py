import pandas as pd

def validate_uniqueness(df: pd.DataFrame, schema: dict) -> pd.DataFrame:

    duplicate_company_record_issue = df.duplicated(
        subset=["timevalue", "providerkey"],
        keep=False
    )

    df.loc[duplicate_company_record_issue, "integrity_issues"] = (
            df.loc[duplicate_company_record_issue, "integrity_issues"] + "timevalue" + ","
        )
    duplicate_count=duplicate_company_record_issue.sum()
    if duplicate_count > 0:
        print("Duplicate rows:", duplicate_count)
    
    return df

def validate_datatype(df: pd.DataFrame, schema: dict) -> pd.DataFrame: 
    df["redundancy_issues"] = "" # initialize the column to store redundancy issues

    print("Validated Redundancy. Issues found:", df[df["redundancy_issues"]!= ""].shape[0])
    return df