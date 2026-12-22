
import pandas as pd
from pathlib import Path

print("=" * 65)
print("       APL LOGISTICS - CUSTOMER PERFORMANCE ANALYSIS")
print("=" * 65)

# 1. Load cleaned dataset
df = pd.read_csv("data/processed/apl_cleaned.csv")

# 2. Create output folder
output = Path("outputs/reports")
output.mkdir(parents=True, exist_ok=True)

# 3. Customer-level performance
customer_performance = (
    df.groupby("Customer Id")
    .agg(
        Records=("Sales", "count"),
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum"),
        Average_Sales=("Sales", "mean"),
        Average_Profit=("Order Profit Per Order", "mean")
    )
    .reset_index()
)

# 4. Sort customers by total sales
top_sales = customer_performance.sort_values(
    by="Total_Sales", ascending=False
).head(10)

# 5. Sort customers by total profit
top_profit = customer_performance.sort_values(
    by="Total_Profit", ascending=False
).head(10)

# 6. Customer segment analysis
segment_performance = (
    df.groupby("Customer Segment")
    .agg(
        Records=("Sales", "count"),
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum"),
        Average_Sales=("Sales", "mean"),
        Average_Profit=("Order Profit Per Order", "mean")
    )
)

segment_performance["Profit_Margin_Percent"] = (
    segment_performance["Total_Profit"]
    / df.groupby("Customer Segment")["Sales"].sum()
    * 100
)

# 7. Save reports
top_sales.to_csv(output / "top_10_customers_by_sales.csv", index=False)
top_profit.to_csv(output / "top_10_customers_by_profit.csv", index=False)
segment_performance.to_csv(output / "customer_segment_performance.csv")

# 8. Display results
print("\n1. TOP 10 CUSTOMERS BY SALES")
print(top_sales.round(2).to_string(index=False))

print("\n2. TOP 10 CUSTOMERS BY PROFIT")
print(top_profit.round(2).to_string(index=False))

print("\n3. CUSTOMER SEGMENT PERFORMANCE")
print(segment_performance.round(2).to_string())

print("\n4. CUSTOMER SUMMARY")
print("Unique customers:", df["Customer Id"].nunique())
print("Customer segments:", df["Customer Segment"].nunique())

print("\n5. REPORTS SAVED")
print("Top customers by sales")
print("Top customers by profit")
print("Customer segment performance")

print("\n" + "=" * 65)
print("       CUSTOMER ANALYSIS COMPLETED")
print("=" * 65)
