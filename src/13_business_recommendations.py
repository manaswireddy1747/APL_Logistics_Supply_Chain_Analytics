
import pandas as pd
from pathlib import Path

print("=" * 70)
print("       APL LOGISTICS - BUSINESS INSIGHTS & RECOMMENDATIONS")
print("=" * 70)

# 1. Load cleaned dataset
df = pd.read_csv("data/processed/apl_cleaned.csv")

# 2. Load previous analysis reports
reports = Path("outputs/reports")
reports.mkdir(parents=True, exist_ok=True)

financial = pd.read_csv(
    reports / "overall_profitability_kpis.csv"
)

discount = pd.read_csv(
    reports / "discount_impact_analysis.csv",
    index_col=0
)

customers = pd.read_csv(
    reports / "customer_segment_performance.csv",
    index_col=0
)

markets = pd.read_csv(
    reports / "market_geographic_performance.csv",
    index_col=0
)

shipping = pd.read_csv(
    reports / "shipping_mode_performance.csv",
    index_col=0
)

# 3. Calculate major business KPIs
total_sales = df["Sales"].sum()
total_profit = df["Order Profit Per Order"].sum()

profit_margin = (total_profit / total_sales) * 100

loss_records = (
    (df["Order Profit Per Order"] < 0).mean() * 100
)

late_records = (
    df["Delivery Status"] == "Late delivery"
).sum()

non_cancelled = (
    df["Delivery Status"] != "Shipping canceled"
).sum()

late_percentage = late_records / non_cancelled * 100

# 4. Identify important business findings
top_sales_market = markets["Total_Sales"].idxmax()

best_margin_market = markets[
    "Profit_Margin_Percent"
].idxmax()

lowest_margin_market = markets[
    "Profit_Margin_Percent"
].idxmin()

best_customer_segment = customers[
    "Total_Profit"
].idxmax()

highest_late_shipping = shipping[
    "Late_Delivery_Percent"
].idxmax()

highest_discount_band = discount[
    "Profit_Margin_Percent"
].idxmin()

# 5. Create business recommendations
recommendations = [
    {
        "Area": "Profitability",
        "Finding": f"Overall profit margin is {profit_margin:.2f}%",
        "Recommendation": "Monitor product-level and category-level profitability regularly."
    },
    {
        "Area": "Discount Management",
        "Finding": f"{highest_discount_band} discount band has the lowest profit margin.",
        "Recommendation": "Review high-discount pricing strategies and evaluate their business value."
    },
    {
        "Area": "Customer Management",
        "Finding": f"{best_customer_segment} segment contributes the highest total profit.",
        "Recommendation": "Study successful customer relationships and develop retention strategies."
    },
    {
        "Area": "Market Performance",
        "Finding": f"{top_sales_market} contributes the highest sales.",
        "Recommendation": "Maintain strong market performance and explore opportunities for sustainable growth."
    },
    {
        "Area": "Market Profitability",
        "Finding": f"{best_margin_market} has the highest market profit margin.",
        "Recommendation": "Study its profitability practices for possible application in other markets."
    },
    {
        "Area": "Low-Margin Market",
        "Finding": f"{lowest_margin_market} has the lowest market profit margin.",
        "Recommendation": "Investigate product mix, discounts and operating conditions in this market."
    },
    {
        "Area": "Delivery Operations",
        "Finding": f"{highest_late_shipping} has the highest late-delivery percentage.",
        "Recommendation": "Investigate scheduling rules and delivery performance before changing shipping policies."
    },
    {
        "Area": "Loss Prevention",
        "Finding": f"{loss_records:.2f}% of records have negative profit.",
        "Recommendation": "Review loss-making products, transactions and pricing decisions."
    }
]

recommendations_df = pd.DataFrame(recommendations)

# 6. Save management report
recommendations_df.to_csv(
    reports / "business_recommendations.csv",
    index=False
)

# 7. Save executive KPI summary
kpi_summary = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Overall Profit Margin",
        "Loss Record Percentage",
        "Late Delivery Percentage",
        "Total Records",
        "Unique Customers"
    ],
    "Value": [
        total_sales,
        total_profit,
        profit_margin,
        loss_records,
        late_percentage,
        len(df),
        df["Customer Id"].nunique()
    ]
})

kpi_summary.to_csv(
    reports / "executive_kpi_summary.csv",
    index=False
)

# 8. Display results
print("\n1. EXECUTIVE BUSINESS KPIs")
print(kpi_summary.round(2).to_string(index=False))

print("\n2. KEY BUSINESS FINDINGS")
print("Top sales market:", top_sales_market)
print("Highest profit margin market:", best_margin_market)
print("Lowest profit margin market:", lowest_margin_market)
print("Most profitable customer segment:", best_customer_segment)
print("Highest late-delivery shipping mode:", highest_late_shipping)
print("Lowest-margin discount band:", highest_discount_band)

print("\n3. MANAGEMENT RECOMMENDATIONS")
print(recommendations_df.to_string(index=False))

print("\n4. REPORTS SAVED")
print("business_recommendations.csv")
print("executive_kpi_summary.csv")

print("\n" + "=" * 70)
print("       BUSINESS RECOMMENDATIONS COMPLETED")
print("=" * 70)
