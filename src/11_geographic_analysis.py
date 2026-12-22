
import pandas as pd
from pathlib import Path

print("=" * 65)
print("       APL LOGISTICS - GEOGRAPHIC PERFORMANCE ANALYSIS")
print("=" * 65)

# 1. Load cleaned dataset
df = pd.read_csv("data/processed/apl_cleaned.csv")

# 2. Create output folder
output = Path("outputs/reports")
output.mkdir(parents=True, exist_ok=True)

# 3. Market performance
market_performance = (
    df.groupby("Market")
    .agg(
        Records=("Sales", "count"),
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum"),
        Average_Sales=("Sales", "mean"),
        Average_Profit=("Order Profit Per Order", "mean")
    )
)

market_performance["Profit_Margin_Percent"] = (
    market_performance["Total_Profit"]
    / df.groupby("Market")["Sales"].sum()
    * 100
)

# 4. Order region performance
region_performance = (
    df.groupby("Order Region")
    .agg(
        Records=("Sales", "count"),
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum"),
        Average_Sales=("Sales", "mean"),
        Average_Profit=("Order Profit Per Order", "mean")
    )
)

region_performance["Profit_Margin_Percent"] = (
    region_performance["Total_Profit"]
    / df.groupby("Order Region")["Sales"].sum()
    * 100
)

# 5. Sort markets by sales and profit
top_markets = market_performance.sort_values(
    by="Total_Sales", ascending=False
)

top_regions = region_performance.sort_values(
    by="Total_Sales", ascending=False
)

# 6. Save reports
market_performance.to_csv(
    output / "market_geographic_performance.csv"
)

region_performance.to_csv(
    output / "region_geographic_performance.csv"
)

# 7. Display results
print("\n1. MARKET PERFORMANCE")
print(top_markets.round(2).to_string())

print("\n2. ORDER REGION PERFORMANCE")
print(top_regions.round(2).to_string())

print("\n3. BEST PERFORMING MARKET BY SALES")
print(top_markets["Total_Sales"].idxmax())

print("\n4. BEST PERFORMING MARKET BY PROFIT MARGIN")
print(market_performance["Profit_Margin_Percent"].idxmax())

print("\n5. LOWEST PERFORMING MARKET BY PROFIT MARGIN")
print(market_performance["Profit_Margin_Percent"].idxmin())

print("\n6. GEOGRAPHIC SUMMARY")
print("Total markets:", df["Market"].nunique())
print("Total order regions:", df["Order Region"].nunique())

print("\n7. REPORTS SAVED")
print("Market performance report")
print("Region performance report")

print("\n" + "=" * 65)
print("       GEOGRAPHIC ANALYSIS COMPLETED")
print("=" * 65)
