
import pandas as pd
from pathlib import Path

print("=" * 65)
print("       APL LOGISTICS - SHIPPING & DELIVERY ANALYSIS")
print("=" * 65)

# 1. Load cleaned dataset
df = pd.read_csv("data/processed/apl_cleaned.csv")

# 2. Create output folder
output = Path("outputs/reports")
output.mkdir(parents=True, exist_ok=True)

# 3. Exclude cancelled shipments from delivery analysis
delivery_df = df[df["Delivery Status"] != "Shipping canceled"].copy()

# 4. Calculate shipping delay
delivery_df["Shipping_Delay_Days"] = (
    delivery_df["Days for shipping (real)"]
    - delivery_df["Days for shipment (scheduled)"]
)

delivery_df["Is_Late"] = (
    delivery_df["Delivery Status"] == "Late delivery"
)

# 5. Shipping mode performance
shipping_performance = (
    delivery_df.groupby("Shipping Mode")
    .agg(
        Records=("Sales", "count"),
        Average_Actual_Days=("Days for shipping (real)", "mean"),
        Average_Scheduled_Days=("Days for shipment (scheduled)", "mean"),
        Average_Delay_Days=("Shipping_Delay_Days", "mean"),
        Late_Records=("Is_Late", "sum")
    )
)

shipping_performance["Late_Delivery_Percent"] = (
    shipping_performance["Late_Records"]
    / shipping_performance["Records"]
    * 100
)

# 6. Market delivery performance
market_delivery = (
    delivery_df.groupby("Market")
    .agg(
        Records=("Sales", "count"),
        Late_Records=("Is_Late", "sum"),
        Average_Actual_Days=("Days for shipping (real)", "mean"),
        Average_Scheduled_Days=("Days for shipment (scheduled)", "mean")
    )
)

market_delivery["Late_Delivery_Percent"] = (
    market_delivery["Late_Records"]
    / market_delivery["Records"]
    * 100
)

# 7. Overall delivery summary
total_records = len(delivery_df)
total_late = int(delivery_df["Is_Late"].sum())

overall_late_percentage = total_late / total_records * 100

average_delay = delivery_df["Shipping_Delay_Days"].mean()

# 8. Save reports
shipping_performance.to_csv(
    output / "shipping_mode_performance.csv"
)

market_delivery.to_csv(
    output / "market_delivery_performance.csv"
)

# 9. Display results
print("\n1. SHIPPING MODE PERFORMANCE")
print(shipping_performance.round(2).to_string())

print("\n2. MARKET DELIVERY PERFORMANCE")
print(market_delivery.round(2).to_string())

print("\n3. OVERALL DELIVERY SUMMARY")
print("Non-cancelled records:", total_records)
print("Late delivery records:", total_late)
print("Late delivery percentage:", round(overall_late_percentage, 2), "%")
print("Average shipping delay (actual - scheduled):",
      round(average_delay, 2), "days")

print("\n4. SHIPPING MODE WITH HIGHEST LATE RATE")
print(shipping_performance["Late_Delivery_Percent"].idxmax())

print("\n5. MARKET WITH HIGHEST LATE RATE")
print(market_delivery["Late_Delivery_Percent"].idxmax())

print("\n6. REPORTS SAVED")
print("Shipping mode performance")
print("Market delivery performance")

print("\n" + "=" * 65)
print("       SHIPPING & DELIVERY ANALYSIS COMPLETED")
print("=" * 65)
