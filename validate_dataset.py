import pandas as pd
from checks.datatype_checks import validate_datatype
from checks.completeness_checks import validate_completeness
import json 

df = pd.read_excel("CaseStudy_Quality_sample25 - Copy.xlsx")
with open("schema.json") as f:
    schema = json.load(f)

df = validate_datatype(df,schema)
df = validate_completeness(df,schema)
df.to_excel('output.xlsx', index=False)