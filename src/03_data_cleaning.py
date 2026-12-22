
import pandas as pd
from pathlib import Path

print("=" * 60)
print("       APL LOGISTICS - DATA CLEANING")
print("=" * 60)

# 1. Load original dataset
input_file = Path("data/raw/APL_Logistics.csv")

df = pd.read_csv(input_file, encoding="latin1")

original_rows = len(df)

print("\n1. ORIGINAL DATASET")
print("Rows:", original_rows)
print("Columns:", len(df.columns))

# 2. Remove unnecessary spaces from text columns
text_columns = df.select_dtypes(include=["object", "str"]).columns

for column in text_columns:
    df[column] = df[column].str.strip()

print("\n2. TEXT CLEANING COMPLETED")

# 3. Handle missing customer last names
df["Customer Lname"] = df["Customer Lname"].fillna("Unknown")

print("\n3. CUSTOMER LAST NAME")
print("Missing values remaining:", df["Customer Lname"].isna().sum())

# 4. Preserve missing zip codes
print("\n4. ZIPCODE VALIDATION")
print("Missing zip codes retained:", df["Customer Zipcode"].isna().sum())

# 5. Check duplicate records
duplicate_count = df.duplicated().sum()

print("\n5. DUPLICATE VALIDATION")
print("Duplicate rows found:", duplicate_count)

# Do not delete records automatically.
# The original dataset has already been checked for duplicates.

# 6. Check profit columns
profit_match = df["Benefit per order"].equals(
    df["Order Profit Per Order"]
)

print("\n6. PROFIT VALIDATION")
print("Profit columns identical:", profit_match)

if not profit_match:
    raise ValueError("Profit columns need investigation!")

# 7. Check essential financial columns
financial_columns = [
    "Sales",
    "Order Item Total",
    "Order Profit Per Order",
    "Order Item Discount"
]

print("\n7. FINANCIAL COLUMN CHECK")

for column in financial_columns:
    print(
        column,
        "- Missing:",
        df[column].isna().sum()
    )

# 8. Preserve negative-profit records
negative_profit_count = (
    df["Order Profit Per Order"] < 0
).sum()

print("\n8. NEGATIVE PROFIT RECORDS PRESERVED")
print("Negative-profit records:", negative_profit_count)

# 9. Save cleaned dataset
output_file = Path("data/processed/apl_cleaned.csv")

output_file.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_file, index=False)

# 10. Save cleaning report
report = pd.DataFrame({
    "Metric": [
        "Original rows",
        "Cleaned rows",
        "Original columns",
        "Missing customer last names remaining",
        "Missing zip codes retained",
        "Duplicate rows",
        "Negative-profit records preserved",
        "Profit columns identical"
    ],
    "Value": [
        original_rows,
        len(df),
        len(df.columns),
        df["Customer Lname"].isna().sum(),
        df["Customer Zipcode"].isna().sum(),
        duplicate_count,
        negative_profit_count,
        profit_match
    ]
})

report.to_csv(
    "outputs/reports/data_cleaning_report.csv",
    index=False
)

print("\n9. FINAL VALIDATION")
print("Cleaned rows:", len(df))
print("Cleaned columns:", len(df.columns))
print("Cleaned file:", output_file)
print("Cleaning report: outputs/reports/data_cleaning_report.csv")

print("\n" + "=" * 60)
print("       DATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 60)
