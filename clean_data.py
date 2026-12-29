import pandas as pd

# Read the original dataset
df = pd.read_csv("input/retail-sales-raw.csv")

# Display the first five records
print("FIRST FIVE RECORDS:")
print(df.head())

# Display total rows and columns
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check exact duplicate records
print("\nEXACT DUPLICATE ROWS:")
print(df.duplicated().sum())

# Check duplicate order IDs
print("\nDUPLICATE ORDER IDs:")
print(df["order_id"].duplicated().sum())

# Display duplicate order ID records
print("\nDUPLICATE ORDER RECORDS:")
print(df[df["order_id"].duplicated(keep=False)])

# Remove exact duplicate records
df_clean = df.drop_duplicates()

# Display records after removing duplicates
print("\nDATASET AFTER REMOVING DUPLICATES:")
print("Original records:", len(df))
print("Records after cleaning:", len(df_clean))
print("Duplicates removed:", len(df) - len(df_clean))

# Identify invalid dates
df_clean["date"] = pd.to_datetime(df_clean["date"], errors="coerce")

invalid_dates = df_clean[df_clean["date"].isnull()]

print("\nINVALID DATE RECORDS:")
print(invalid_dates)

print("\nTOTAL INVALID DATES:")
print(len(invalid_dates))

# Identify missing unit prices
missing_prices = df_clean[df_clean["unit_price"].isnull()]

print("\nRECORDS WITH MISSING UNIT PRICES:")
print(missing_prices)

print("\nTOTAL MISSING UNIT PRICES:")
print(len(missing_prices))

# Clean category names by removing extra spaces
df_clean["category"] = df_clean["category"].str.strip()

print("\nCATEGORY VALUES AFTER CLEANING:")
print(df_clean["category"].unique())

# Identify records that need to be quarantined
quarantine = df_clean[
    df_clean["date"].isnull() |
    df_clean["unit_price"].isnull()
]

print("\nRECORDS TO BE QUARANTINED:")
print(quarantine)

print("\nTOTAL QUARANTINED RECORDS:")
print(len(quarantine))

# Separate valid records from quarantined records
clean_records = df_clean[
    df_clean["date"].notnull() &
    df_clean["unit_price"].notnull()
].copy()

print("\nACCEPTED CLEAN RECORDS:")
print(clean_records)

print("\nTOTAL ACCEPTED RECORDS:")
print(len(clean_records))

# Check returned transaction values
print("\nRETURNED TRANSACTION DETAILS:")
print(clean_records["returned"].value_counts(dropna=False))

# Calculate sales amount for non-returned transactions
clean_records["sales_amount"] = (
    clean_records["quantity"] * clean_records["unit_price"]
)

# Display only non-returned transactions
sales_records = clean_records[clean_records["returned"] == 0].copy()

print("\nSALES AMOUNT DETAILS:")
print(sales_records[["order_id", "quantity", "unit_price", "sales_amount"]].head(10))

print("\nTOTAL NON-RETURNED TRANSACTIONS:")
print(len(sales_records))

# Save cleaned records
sales_records.to_csv("output/clean_retail_sales.csv", index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")

# Save all accepted records
clean_records.to_csv("output/all_accepted_records.csv", index=False)

# Save quarantined records
quarantine.to_csv("output/quarantined_records.csv", index=False)

print("\nACCEPTED AND QUARANTINED FILES SAVED SUCCESSFULLY!")

# Create quality log
quality_log = pd.DataFrame({
    "Description": [
        "Original records",
        "Exact duplicate records removed",
        "Records after duplicate removal",
        "Invalid or missing dates",
        "Missing unit prices",
        "Quarantined records",
        "Accepted records",
        "Returned transactions",
        "Non-returned transactions"
    ],
    "Count": [
        len(df),
        df.duplicated().sum(),
        len(df_clean),
        df_clean["date"].isnull().sum(),
        df_clean["unit_price"].isnull().sum(),
        len(quarantine),
        len(clean_records),
        (clean_records["returned"] == 1).sum(),
        len(sales_records)
    ]
})

quality_log.to_csv("output/quality_log.csv", index=False)

print("\nQUALITY LOG CREATED SUCCESSFULLY!")
print(quality_log)