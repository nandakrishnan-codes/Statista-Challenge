# Statista Challenge -  Implementing data quality checks

The task is to perform automated quality checks on the input file and generate an output file - output.xlsx with extra columns stating the potential data issues.

## Quality checks

1. **Data Type checks**
    - Makes sure the data types are consistent with respect to the schema.

2. **Completeness**
    - Checks if the mandatory fields (timevalue, providerkey, companynameofficial) are not empty. 
    - REVENUE and unit_REVENUE must be consistent, if only one of them is present then its flagged as incomplete 

3. **Redundancy**
    - Makes sure no rows with timevalue and providerkey combined are repeated.
    - Makes sure REVENUE is not repeated for a particular providerkey (assuming it to be strange)

4. **Plausibility** 
    - Makes sure the integer values are plausible (specified in schema)
    - Checks if the REVENUE lies within the plausible range (using IQR method), otherwise marked as outliers.

5. **Semantic inconsistency** (Using LLM) 
    - Makes sure the values for Country (geonameen) and Currency (unit_REVENUE) are consistent

## Visible flaws
1. companynameofficial missing.
2. fiscalenddate of 6th march is strange 
3. Country (geonameen) and Currency (unit_REVENUE) is sometimes inconsistent 
4. REVENUE and unit_REVENUE both or none must be empty
5. REVENUE is sometimes negative
6. REVENUE might be sometimes out of the plausible range
7. REVENUE repeating exactly for a particular productkey is strange.
8. fiscalenddate is sometimes have inconsistent year with respect to the timevalue

## Project Structure
```
Project-root/
│
├── Checks/
│ ├── completeness_check.py
│ ├── datatype_checks.py
│ ├── plausibility_checks.py
│ ├── redundancy_checks.py
│ └── semantic_checks.py
│
├── input/
│ ├── plausibility_issues.xlsx (deliberately added issues)
│ └── CaseStudy_Quality_sample25.xlsx (actual input)
│
├── output/
│ ├── output.xlsx (actual output)
│ └── plausibility_issues_output.xlsx 
│
├── plausibility_checker.ipynb (for demonstration purpose)
├── prompts_trails.txt (progression of LLMs prompt engineering)
├── requirements.txt
├── README.md
├── schema.json (schema assumed for the table)
└── validate_dataset.py (main entry point)
```
