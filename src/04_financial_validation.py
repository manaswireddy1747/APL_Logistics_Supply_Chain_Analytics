
import pandas as pd
import numpy as np

print("=" * 65)
print("       APL LOGISTICS - FINANCIAL DATA VALIDATION")
print("=" * 65)

# 1. Load cleaned dataset
df = pd.read_csv("data/processed/apl_cleaned.csv", encoding="latin1")

print("\n1. DATASET LOADED")
print("Rows:", len(df))

# Function to compare two calculations
def compare_values(column_name, first, second):
    matches = np.isclose(first, second, rtol=1e-5, atol=0.01)

    print(f"\n{column_name}")
    print("Matching records:", matches.sum())
    print("Non-matching records:", (~matches).sum())
    print("Match percentage:", round(matches.mean() * 100, 2), "%")


# 2. Check whether Sales equals product price × quantity
calculated_sales = (
    df["Order Item Product Price"] * df["Order Item Quantity"]
)

compare_values(
    "TEST 1: Sales vs Product Price × Quantity",
    df["Sales"],
    calculated_sales
)

# 3. Check whether Order Item Total equals Sales minus Discount
calculated_total = df["Sales"] - df["Order Item Discount"]

compare_values(
    "TEST 2: Order Item Total vs Sales - Discount",
    df["Order Item Total"],
    calculated_total
)

# 4. Compare Sales per customer with Order Item Total
compare_values(
    "TEST 3: Sales per customer vs Order Item Total",
    df["Sales per customer"],
    df["Order Item Total"]
)

# 5. Compare customer ID columns
customer_id_match = (
    df["Customer Id"] == df["Order Customer Id"]
)

print("\nTEST 4: Customer Id vs Order Customer Id")
print("Matching records:", customer_id_match.sum())
print("Non-matching records:", (~customer_id_match).sum())
print(
    "Match percentage:",
    round(customer_id_match.mean() * 100, 2),
    "%"
)

# 6. Check profit ratio relationship
valid_rows = df["Order Item Total"] != 0

calculated_profit_ratio = (
    df.loc[valid_rows, "Order Profit Per Order"]
    / df.loc[valid_rows, "Order Item Total"]
)

compare_values(
    "TEST 5: Profit Ratio vs Profit / Order Item Total",
    df.loc[valid_rows, "Order Item Profit Ratio"],
    calculated_profit_ratio
)

# 7. Save a financial summary
summary = pd.DataFrame({
    "Metric": [
        "Average Sales",
        "Average Order Item Total",
        "Average Order Item Discount",
        "Average Order Profit",
        "Average Profit Ratio",
        "Negative Profit Records"
    ],
    "Value": [
        df["Sales"].mean(),
        df["Order Item Total"].mean(),
        df["Order Item Discount"].mean(),
        df["Order Profit Per Order"].mean(),
        df["Order Item Profit Ratio"].mean(),
        (df["Order Profit Per Order"] < 0).sum()
    ]
})

summary.to_csv(
    "outputs/reports/financial_summary.csv",
    index=False
)

print("\n7. FINANCIAL SUMMARY")
print(summary.to_string(index=False))

print("\nFinancial summary saved to:")
print("outputs/reports/financial_summary.csv")

print("\n" + "=" * 65)
print("       FINANCIAL VALIDATION COMPLETED")
print("=" * 65)
