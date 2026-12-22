import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

print("=" * 60)
print("       APL LOGISTICS - BUSINESS VISUALIZATIONS")
print("=" * 60)

# Load cleaned data
df = pd.read_csv("data/processed/apl_cleaned.csv")

# Create figures folder
output = Path("outputs/figures")
output.mkdir(parents=True, exist_ok=True)

# Professional chart styling
sns.set_theme(style="whitegrid", palette="viridis")


# CHART 1: TOP 10 PRODUCTS BY SALES
product_sales = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(12, 7))
product_sales.plot(kind="barh")
plt.title("Top 10 Products by Total Sales", fontsize=16)
plt.xlabel("Total Sales")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(output / "01_top_products.png", dpi=300)
plt.close()


# CHART 2: TOP 10 CATEGORIES BY SALES
category_sales = (
    df.groupby("Category Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(12, 7))
category_sales.plot(kind="barh")
plt.title("Top 10 Categories by Total Sales", fontsize=16)
plt.xlabel("Total Sales")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig(output / "02_top_categories.png", dpi=300)
plt.close()


# CHART 3: SALES BY MARKET
market_sales = (
    df.groupby("Market")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
sns.barplot(x=market_sales.index, y=market_sales.values)
plt.title("Sales Performance by Market", fontsize=16)
plt.xlabel("Market")
plt.ylabel("Total Sales")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(output / "03_market_sales.png", dpi=300)
plt.close()


# CHART 4: DELIVERY STATUS DISTRIBUTION
delivery_counts = df["Delivery Status"].value_counts()

plt.figure(figsize=(10, 6))
sns.barplot(
    x=delivery_counts.index,
    y=delivery_counts.values
)
plt.title("Delivery Status Distribution", fontsize=16)
plt.xlabel("Delivery Status")
plt.ylabel("Number of Records")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(output / "04_delivery_status.png", dpi=300)
plt.close()


# CHART 5: SALES VS PROFIT BY MARKET
market_financials = (
    df.groupby("Market")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Order Profit Per Order", "sum")
    )
    .reset_index()
)

market_melted = market_financials.melt(
    id_vars="Market",
    value_vars=["Total_Sales", "Total_Profit"],
    var_name="Financial Metric",
    value_name="Amount"
)

plt.figure(figsize=(12, 7))
sns.barplot(
    data=market_melted,
    x="Market",
    y="Amount",
    hue="Financial Metric"
)
plt.title("Sales vs Profit by Market", fontsize=16)
plt.xlabel("Market")
plt.ylabel("Amount")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(output / "05_sales_vs_profit.png", dpi=300)
plt.close()


print("\n5 BUSINESS CHARTS CREATED SUCCESSFULLY!")

print("\nSaved chart files:")
for file in sorted(output.glob("*.png")):
    print(file)

print("\n" + "=" * 60)
print("       VISUALIZATION COMPLETED")
print("=" * 60)