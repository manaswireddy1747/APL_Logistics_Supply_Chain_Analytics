import pandas as pd
from pathlib import Path

print("=" * 65)
print("       APL LOGISTICS - EXPLORATORY DATA ANALYSIS")
print("=" * 65)

# 1. Load cleaned dataset
df = pd.read_csv("data/processed/apl_cleaned.csv")

print("\n1. DATASET LOADED")
print("Total records:", len(df))

# Create output folder
output = Path("outputs/reports")
output.mkdir(parents=True, exist_ok=True)

# 2. Sales and profit analysis
financial_summary = df[
    ["Sales", "Order Item Total", "Order Item Discount",
     "Order Profit Per Order"]
].agg(["sum", "mean", "min", "max"]).round(2)

financial_summary.to_csv(output / "eda_financial_summary.csv")

print("\n2. FINANCIAL ANALYSIS")
print(financial_summary)

# 3. Product performance
product_summary = (
    df.groupby("Product Name")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum"),
        Total_Quantity=("Order Item Quantity", "sum"),
        Records=("Product Name", "count")
    )
    .sort_values("Total_Sales", ascending=False)
)

product_summary.to_csv(output / "product_performance.csv")

print("\n3. TOP 10 PRODUCTS BY SALES")
print(product_summary.head(10).round(2))

# 4. Category performance
category_summary = (
    df.groupby("Category Name")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum"),
        Records=("Category Name", "count")
    )
    .sort_values("Total_Sales", ascending=False)
)

category_summary.to_csv(output / "category_performance.csv")

print("\n4. TOP 10 CATEGORIES BY SALES")
print(category_summary.head(10).round(2))

# 5. Market performance
market_summary = (
    df.groupby("Market")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum"),
        Records=("Market", "count")
    )
    .sort_values("Total_Sales", ascending=False)
)

market_summary.to_csv(output / "market_performance.csv")

print("\n5. MARKET PERFORMANCE")
print(market_summary.round(2))

# 6. Shipping performance
shipping_summary = (
    df.groupby("Shipping Mode")
    .agg(
        Average_Actual_Days=("Days for shipping (real)", "mean"),
        Average_Scheduled_Days=("Days for shipment (scheduled)", "mean"),
        Average_Profit=("Order Profit Per Order", "mean"),
        Records=("Shipping Mode", "count")
    )
    .round(2)
)

shipping_summary.to_csv(output / "shipping_performance.csv")

print("\n6. SHIPPING MODE PERFORMANCE")
print(shipping_summary)

# 7. Delivery status analysis
delivery_summary = (
    df.groupby("Delivery Status")
    .agg(
        Records=("Delivery Status", "count"),
        Average_Profit=("Order Profit Per Order", "mean"),
        Average_Sales=("Sales", "mean")
    )
    .round(2)
)

delivery_summary.to_csv(output / "delivery_performance.csv")

print("\n7. DELIVERY STATUS ANALYSIS")
print(delivery_summary)

print("\n8. REPORTS SAVED")
print("All EDA reports saved inside:", output)

print("\n" + "=" * 65)
print("       INITIAL EDA COMPLETED SUCCESSFULLY")
print("=" * 65)