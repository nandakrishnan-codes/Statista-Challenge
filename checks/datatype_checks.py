import pandas as pd

def validate_datatype(df: pd.DataFrame, schema: dict) -> pd.DataFrame:

    df["datatype_issues"] = "" # initialize the column to store integrity issues
    for col, rules in schema.items():
        dtype = rules["dtype"]

        if dtype == "int64":
            converted = pd.to_numeric(df[col], errors="coerce")
        elif dtype == "float64":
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
            df.loc[invalid, "datatype_issues"] + col + ","
        )

    print("Validated datatype issues. Issues found:", df[df["datatype_issues"]!= ""].shape[0])
    return df
