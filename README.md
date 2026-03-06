Statista Challenge -  Implementing data quality checks

Quality checks
1. Completeness - Missing critical values, % of missing values per row and column, 
2. Correctness - Data type, date formatting, range, spacing, 
3. Consistency - Logical contradictions, country currency, revenue currency 
4. Plausibility - Outliers, negative values, revenue repeated, industry code mismatch
5. Semantic inconsistency (Using LLM) - temporal anomaly, Industry vs Company Name Mismatch, grouped inconsistency
6. Redundancy - Repeating columns

visible flaws
1. check if provider key, company name, industry code are consistent?
2. Company name missing - Done
3. check if year and (provider key, company name, industry code) is unique
4. Fiscal period end of 6th march is strange
5. Country name and currency must be consistent
6. Revenue and currency both or none must be empty
7. Invalid revenue format and there expected format
8. Revenue outliers and redundancy by exact match
9. Negative revenue - Done
10. Industry code must be consistent
11. Date format inconsistent - Done





Keep the fields dynamic using a json utility
Validating with the excel file



Excel Checks
Checked the distinct counts for providerkey, company name, and industry code and compared for equality