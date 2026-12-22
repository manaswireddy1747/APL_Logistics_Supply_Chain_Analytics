
import pandas as pd

# ==========================================
# APL LOGISTICS - DATASET INSPECTION
# ==========================================

print("=" * 60)
print("       APL LOGISTICS SUPPLY CHAIN ANALYTICS")
print("               DATASET INSPECTION")
print("=" * 60)

# Step 1: Load the original dataset
df = pd.read_csv("data/raw/APL_Logistics.csv", encoding="latin1")

# Step 2: Dataset dimensions
print("\n1. DATASET DIMENSIONS")
print("-" * 40)
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# Step 3: First five records
print("\n2. FIRST FIVE RECORDS")
print("-" * 40)
print(df.head().to_string())

# Step 4: Column names
print("\n3. COLUMN NAMES")
print("-" * 40)
for number, column in enumerate(df.columns, start=1):
    print(number, "-", column)

# Step 5: Data types
print("\n4. DATA TYPES")
print("-" * 40)
print(df.dtypes.to_string())

# Step 6: Dataset information
print("\n5. DATASET INFORMATION")
print("-" * 40)
df.info()

# Step 7: Missing values
print("\n6. MISSING VALUES")
print("-" * 40)
missing = df.isnull().sum()
print(missing[missing > 0] if missing.any() else "No missing values")

# Step 8: Duplicate records
print("\n7. DUPLICATE RECORDS")
print("-" * 40)
print("Duplicate rows:", df.duplicated().sum())

# Step 9: Unique values
print("\n8. UNIQUE VALUES")
print("-" * 40)

possible_columns = [
    "Customer Id",
    "Product Name",
    "Category Name",
    "Order Region",
    "Market"
]

for column in possible_columns:
    if column in df.columns:
        print(f"Unique {column}: {df[column].nunique()}")

# Step 10: Numerical summary
print("\n9. NUMERICAL SUMMARY")
print("-" * 40)
print(df.describe().to_string())

print("\n" + "=" * 60)
print("       DATASET INSPECTION COMPLETED!")
print("=" * 60)
