import pandas as pd
from checks.datatype_checks import validate_datatype
from checks.redundancy_checks import validate_redundancy
from checks.completeness_checks import validate_completeness
from checks.plausibility_checks import validate_plausibility
from checks.semantic_checks import semantic_inconsistency
import json 
import logging

def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        force=True
    )

    logging.info("Loading dataset")

    df = pd.read_excel("input/CaseStudy_Quality_sample25.xlsx")

    with open("schema.json") as f:
        schema = json.load(f)

    df = validate_datatype(df, schema)

    df = validate_completeness(df, schema)

    df = validate_redundancy(df)

    df = validate_plausibility(df, schema)

    df = semantic_inconsistency(df, approach=2)

    logging.info("Saving output")
    df.to_excel("output/output.xlsx", index=False)

    logging.info("Validation pipeline finished")


if __name__ == "__main__":
    main()