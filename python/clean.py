
import pandas as pd
import os

# 1. Extract data
orders = pd.read_csv("data/olist_orders_dataset.csv")

print("Original Records:", len(orders))

# 2. Remove exact duplicate rows
orders = orders.drop_duplicates()

# 3. Convert date columns
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )

# 4. Check missing values
print("\nMissing Values:")
print(orders.isnull().sum())

# 5. Check duplicates
print("\nDuplicate Records:", orders.duplicated().sum())

# 6. Save cleaned data
os.makedirs("data/processed", exist_ok=True)

orders.to_csv(
    "data/processed/cleaned_orders.csv",
    index=False
)

print("\nCleaned Records:", len(orders))
print("Cleaned data saved successfully!")
