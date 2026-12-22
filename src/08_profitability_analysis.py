import pandas as pd
from pathlib import Path

print("=" * 65)
print("       APL LOGISTICS - ADVANCED PROFITABILITY ANALYSIS")
print("=" * 65)

df = pd.read_csv("data/processed/apl_cleaned.csv")

output = Path("outputs/reports")
output.mkdir(parents=True, exist_ok=True)

# 1. Overall profitability
total_sales = df["Sales"].sum()
total_profit = df["Order Profit Per Order"].sum()

profit_margin = (total_profit / total_sales) * 100

print("\n1. OVERALL PROFITABILITY")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Overall Profit Margin:", round(profit_margin, 2), "%")

# 2. Product profitability
product_profit = (
    df.groupby("Product Name")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum"),
        Records=("Product Name", "count")
    )
)

product_profit["Profit_Margin_Percent"] = (
    product_profit["Total_Profit"]
    / product_profit["Total_Sales"] * 100
)

product_profit = product_profit.sort_values(
    "Total_Profit", ascending=False
)

product_profit.to_csv(output / "product_profitability.csv")

print("\n2. TOP 10 MOST PROFITABLE PRODUCTS")
print(product_profit.head(10).round(2))

print("\n3. ACTUAL LOSS-MAKING PRODUCTS")

loss_products = product_profit[
    product_profit["Total_Profit"] < 0
].sort_values("Total_Profit")

print(loss_products.round(2).to_string())

print("\nTOTAL LOSS-MAKING PRODUCTS:", len(loss_products))

# 3. Category profitability
category_profit = (
    df.groupby("Category Name")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum"),
        Records=("Category Name", "count")
    )
)

category_profit["Profit_Margin_Percent"] = (
    category_profit["Total_Profit"]
    / category_profit["Total_Sales"] * 100
)

category_profit = category_profit.sort_values(
    "Total_Profit", ascending=False
)

category_profit.to_csv(output / "category_profitability.csv")

print("\n4. CATEGORY PROFITABILITY")
print(category_profit.round(2))

# 4. Market profitability
market_profit = (
    df.groupby("Market")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum")
    )
)

market_profit["Profit_Margin_Percent"] = (
    market_profit["Total_Profit"]
    / market_profit["Total_Sales"] * 100
)

market_profit.to_csv(output / "market_profitability.csv")

print("\n5. MARKET PROFITABILITY")
print(market_profit.round(2))

# 5. Discount analysis
df["Discount_Band"] = pd.cut(
    df["Order Item Discount Rate"],
    bins=[-0.001, 0.05, 0.10, 0.15, 0.20, 0.251],
    labels=["0-5%", "5-10%", "10-15%", "15-20%", "20-25%"]
)

discount_analysis = (
    df.groupby("Discount_Band", observed=False)
    .agg(
        Records=("Discount_Band", "count"),
        Average_Discount=("Order Item Discount Rate", "mean"),
        Average_Sales=("Sales", "mean"),
        Average_Profit=("Order Profit Per Order", "mean"),
        Total_Profit=("Order Profit Per Order", "sum")
    )
)

discount_analysis.to_csv(output / "discount_analysis.csv")

print("\n6. DISCOUNT BAND ANALYSIS")
print(discount_analysis.round(2))

# 6. Save overall KPI report
kpi_report = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Overall Profit Margin",
        "Negative Profit Records",
        "Negative Profit Percentage"
    ],
    "Value": [
        total_sales,
        total_profit,
        profit_margin,
        (df["Order Profit Per Order"] < 0).sum(),
        (df["Order Profit Per Order"] < 0).mean() * 100
    ]
})

kpi_report.to_csv(output / "overall_profitability_kpis.csv", index=False)

print("\n7. REPORTS SAVED")
print("All profitability reports saved in:", output)

print("\n" + "=" * 65)
print("       PROFITABILITY ANALYSIS COMPLETED")
print("=" * 65)