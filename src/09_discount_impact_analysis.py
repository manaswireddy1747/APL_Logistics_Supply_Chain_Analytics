import pandas as pd
from pathlib import Path

print("=" * 65)
print("       APL LOGISTICS - DISCOUNT IMPACT ANALYSIS")
print("=" * 65)

df = pd.read_csv("data/processed/apl_cleaned.csv")

output = Path("outputs/reports")
output.mkdir(parents=True, exist_ok=True)

# 1. Create discount groups
df["Discount_Band"] = pd.cut(
    df["Order Item Discount Rate"],
    bins=[-0.001, 0.05, 0.10, 0.15, 0.20, 0.251],
    labels=["0-5%", "5-10%", "10-15%", "15-20%", "20-25%"]
)

# 2. Calculate discount impact
discount_impact = (
    df.groupby("Discount_Band", observed=False)
    .agg(
        Records=("Sales", "count"),
        Average_Discount=("Order Item Discount Rate", "mean"),
        Average_Sales=("Sales", "mean"),
        Average_Profit=("Order Profit Per Order", "mean"),
        Total_Profit=("Order Profit Per Order", "sum")
    )
)

# 3. Calculate profit margin
discount_impact["Profit_Margin_Percent"] = (
    discount_impact["Total_Profit"]
    / df.groupby("Discount_Band", observed=False)["Sales"].sum()
    * 100
)

# 4. Calculate loss-making percentage
loss_records = (
    df.assign(Is_Loss=df["Order Profit Per Order"] < 0)
    .groupby("Discount_Band", observed=False)["Is_Loss"]
    .mean() * 100
)

discount_impact["Loss_Record_Percentage"] = loss_records

discount_impact.to_csv(output / "discount_impact_analysis.csv")

print("\n1. DISCOUNT IMPACT SUMMARY")
print(discount_impact.round(2).to_string())

# 5. Correlation analysis
correlation = df[
    ["Order Item Discount Rate", "Order Profit Per Order"]
].corr().iloc[0, 1]

print("\n2. DISCOUNT AND PROFIT CORRELATION")
print("Correlation:", round(correlation, 4))

# 6. Save correlation report
pd.DataFrame({
    "Metric": ["Discount Rate vs Order Profit Correlation"],
    "Value": [correlation]
}).to_csv(output / "discount_profit_correlation.csv", index=False)

print("\n3. REPORTS SAVED")
print("Discount impact:", output / "discount_impact_analysis.csv")
print("Correlation:", output / "discount_profit_correlation.csv")

print("\n" + "=" * 65)
print("       DISCOUNT IMPACT ANALYSIS COMPLETED")
print("=" * 65)