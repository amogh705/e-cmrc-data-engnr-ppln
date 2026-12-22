
import pandas as pd
from sqlalchemy import create_engine, URL

# Step 1: Read cleaned CSV file
orders = pd.read_csv(
    "data/processed/cleaned_orders.csv"
)

print("Cleaned data loaded successfully")
print("Total Records:", len(orders))

# Step 2: Convert date columns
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

# Step 3: Create MySQL connection
connection_url = URL.create(
    "mysql+pymysql",
    username="root",
    password="Amogh@123456",
    host="localhost",
    port=3306,
    database="ecommerce_db"
)

engine = create_engine(connection_url)

# Step 4: Load data into MySQL
orders.to_sql(
    name="orders",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Data successfully loaded into MySQL!")

# Step 5: Verify records
with engine.connect() as connection:
    result = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM orders"
    )
    print("Records in MySQL:", result.scalar())

engine.dispose()
