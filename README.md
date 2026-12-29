# Retail Data Cleaning Project

## Project Overview
This project focuses on cleaning retail transaction records by identifying duplicate records, invalid dates and missing unit prices.

## Tools Used
- Python
- Pandas
- OpenPyXL
- Visual Studio Code

## Input Files
- retail-sales-raw.csv
- data-dictionary.xlsx

## Cleaning Operations
1. Inspected the original retail dataset.
2. Identified and removed exact duplicate records.
3. Identified invalid or missing dates.
4. Identified missing unit prices.
5. Standardized category names by removing extra spaces.
6. Separated valid and invalid records.
7. Calculated sales amounts for non-returned transactions.
8. Exported cleaned records and a quality log.

## Cleaning Results
- Original records: 525
- Records after duplicate removal: 500
- Quarantined records: 17
- Accepted records: 483
- Returned transactions: 39
- Non-returned transactions: 444

## Validation
Three validation tests were performed:
1. Normal dataset test.
2. Missing input file test.
3. Invalid data test.

All three tests produced the expected results.

## Limitations
- Invalid dates and missing unit prices are quarantined.
- The project uses a simulated retail dataset.
- Duplicate order IDs are not automatically removed unless the entire row is an exact duplicate.