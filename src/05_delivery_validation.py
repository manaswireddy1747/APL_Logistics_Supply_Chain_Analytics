import pandas as pd
from pathlib import Path

print("=" * 65)
print("       APL LOGISTICS - DELIVERY PERFORMANCE VALIDATION")
print("=" * 65)

# 1. Load cleaned dataset
df = pd.read_csv("data/processed/apl_cleaned.csv")

print("\n1. DATASET LOADED")
print("Rows:", len(df))

# 2. Compare actual and scheduled shipping days
actual = df["Days for shipping (real)"]
scheduled = df["Days for shipment (scheduled)"]

df["Calculated Delivery Status"] = "Shipping on time"

df.loc[actual > scheduled, "Calculated Delivery Status"] = "Late delivery"
df.loc[actual < scheduled, "Calculated Delivery Status"] = "Advance shipping"

# 3. Exclude cancelled shipments from delivery-status comparison
valid = df["Delivery Status"] != "Shipping canceled"

status_mismatches = (
    df.loc[valid, "Delivery Status"]
    != df.loc[valid, "Calculated Delivery Status"]
)

print("\n2. DELIVERY STATUS VALIDATION")
print("Records checked:", valid.sum())
print("Matching records:", (~status_mismatches).sum())
print("Mismatching records:", status_mismatches.sum())

# 4. Validate late delivery risk
calculated_risk = (actual > scheduled).astype(int)

risk_mismatches = (
    df.loc[valid, "Late_delivery_risk"]
    != calculated_risk.loc[valid]
)

print("\n3. LATE DELIVERY RISK VALIDATION")
print("Records checked:", valid.sum())
print("Matching records:", (~risk_mismatches).sum())
print("Mismatching records:", risk_mismatches.sum())

# 5. Actual delivery performance
print("\n4. ACTUAL DELIVERY PERFORMANCE")
print(df["Delivery Status"].value_counts())

# 6. Shipping delay calculation
df["Shipping Delay Days"] = actual - scheduled

print("\n5. SHIPPING DELAY SUMMARY")
print("Average delay (days):", round(df["Shipping Delay Days"].mean(), 2))
print("Maximum delay (days):", df["Shipping Delay Days"].max())
print("Minimum delay (days):", df["Shipping Delay Days"].min())

# 7. Save validation report
report = pd.DataFrame({
    "Metric": [
        "Total records",
        "Records checked (excluding cancelled)",
        "Delivery status mismatches",
        "Late risk mismatches",
        "Average shipping delay days",
        "Maximum shipping delay days",
        "Minimum shipping delay days"
    ],
    "Value": [
        len(df),
        valid.sum(),
        status_mismatches.sum(),
        risk_mismatches.sum(),
        round(df["Shipping Delay Days"].mean(), 2),
        df["Shipping Delay Days"].max(),
        df["Shipping Delay Days"].min()
    ]
})

Path("outputs/reports").mkdir(parents=True, exist_ok=True)
report.to_csv(
    "outputs/reports/delivery_validation_report.csv",
    index=False
)

print("\n6. REPORT SAVED")
print("outputs/reports/delivery_validation_report.csv")

print("\n" + "=" * 65)
print("       DELIVERY VALIDATION COMPLETED")
print("=" * 65)