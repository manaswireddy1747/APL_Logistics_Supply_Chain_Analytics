import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "apl_cleaned.csv"
OUTPUT_FILE = BASE_DIR / "data" / "deployment" / "apl_dashboard_demo.csv"

# Load private cleaned dataset
df = pd.read_csv(INPUT_FILE)

# Keep only business analysis columns
safe_columns = [
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Delivery Status",
    "Category Name",
    "Customer Segment",
    "Market",
    "Order Item Discount Rate",
    "Sales",
    "Order Profit Per Order",
    "Order Region",
    "Product Name",
    "Shipping Mode"
]

safe_df = df[safe_columns].copy()
# Convert exact discount rates into broader discount bands
safe_df["Discount_Band"] = pd.cut(
    safe_df["Order Item Discount Rate"] * 100,
    bins=[-0.01, 5, 10, 15, 20, 25],
    labels=["0-5%", "5-10%", "10-15%", "15-20%", "20-25%"]
)

# Aggregate data to avoid publishing individual order records
group_columns = [
    "Category Name",
    "Customer Segment",
    "Market",
    "Order Region",
    "Product Name",
    "Shipping Mode",
    "Delivery Status",
    "Discount_Band"
]

deployment_df = (
    safe_df.groupby(group_columns, dropna=False)
    .agg(
        Records=("Sales", "count"),
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum"),
        Average_Actual_Days=("Days for shipping (real)", "mean"),
        Average_Scheduled_Days=("Days for shipment (scheduled)", "mean")
    )
    .reset_index()
)


# Suppress groups containing fewer than 20 records
minimum_group_size = 20

deployment_df = deployment_df[
    deployment_df["Records"] >= minimum_group_size
].copy()
# Save deployment dataset
deployment_df.to_csv(OUTPUT_FILE, index=False)

print("=" * 60)
print("APL LOGISTICS - DEPLOYMENT DATA CREATION")
print("=" * 60)

print("Original records:", len(df))
print("Aggregated records:", len(deployment_df))
print("Columns:", len(deployment_df.columns))
print("Output file:", OUTPUT_FILE)

print("\nDeployment dataset preview:")
print(deployment_df.head())

print("\nDeployment data created successfully!")