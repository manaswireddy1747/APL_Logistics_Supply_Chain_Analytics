
import pandas as pd

# Load original dataset
df = pd.read_csv(
    "data/raw/APL_Logistics.csv",
    encoding="latin1"
)

print("=" * 60)
print("       APL LOGISTICS - DATA QUALITY AUDIT")
print("=" * 60)

# 1. Check whether two profit columns are identical
print("\n1. PROFIT COLUMN VALIDATION")

profit_match = df["Benefit per order"].equals(
    df["Order Profit Per Order"]
)

print("Are profit columns identical?", profit_match)

# 2. Check sales and order item total
print("\n2. SALES VALIDATION")

print(
    "Are Sales and Order Item Total identical?",
    df["Sales"].equals(df["Order Item Total"])
)

# 3. Negative profit records
print("\n3. NEGATIVE PROFIT ANALYSIS")

negative_profit = df[df["Order Profit Per Order"] < 0]

print("Negative profit records:", len(negative_profit))
print(
    "Percentage of negative profit records:",
    round(len(negative_profit) / len(df) * 100, 2),
    "%"
)

# 4. Delivery status distribution
print("\n4. DELIVERY STATUS DISTRIBUTION")

print(df["Delivery Status"].value_counts())

# 5. Shipping mode distribution
print("\n5. SHIPPING MODE DISTRIBUTION")

print(df["Shipping Mode"].value_counts())

# 6. Order status distribution
print("\n6. ORDER STATUS DISTRIBUTION")

print(df["Order Status"].value_counts())

# 7. Discount analysis
print("\n7. DISCOUNT ANALYSIS")

print("Minimum discount rate:", df["Order Item Discount Rate"].min())
print("Maximum discount rate:", df["Order Item Discount Rate"].max())
print("Average discount rate:", round(df["Order Item Discount Rate"].mean(), 4))

# 8. Check zero or negative quantities
print("\n8. QUANTITY VALIDATION")

print("Zero quantities:", (df["Order Item Quantity"] == 0).sum())
print("Negative quantities:", (df["Order Item Quantity"] < 0).sum())

# 9. Check shipping day values
print("\n9. SHIPPING DAY VALIDATION")

print("Minimum actual shipping days:", df["Days for shipping (real)"].min())
print("Maximum actual shipping days:", df["Days for shipping (real)"].max())

print("Minimum scheduled shipping days:", df["Days for shipment (scheduled)"].min())
print("Maximum scheduled shipping days:", df["Days for shipment (scheduled)"].max())

# 10. Check late delivery risk values
print("\n10. LATE DELIVERY RISK VALUES")

print(df["Late_delivery_risk"].value_counts(dropna=False))

print("\n" + "=" * 60)
print("          DATA QUALITY AUDIT COMPLETED")
print("=" * 60)
