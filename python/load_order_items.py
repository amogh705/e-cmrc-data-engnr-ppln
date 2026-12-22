
import pandas as pd
from sqlalchemy import create_engine, URL

# Read order items CSV
items = pd.read_csv(
    "data/olist_order_items_dataset.csv"
)

print("Total order items:", len(items))

# Create MySQL connection
connection_url = URL.create(
    "mysql+pymysql",
    username="root",
    password="Amogh@123456",
    host="localhost",
    port=3306,
    database="ecommerce_db"
)

engine = create_engine(connection_url)

# Load data into MySQL
items.to_sql(
    name="order_items",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Order items loaded successfully!")

# Verify records
with engine.connect() as connection:
    result = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM order_items"
    )
    print("Records in MySQL:", result.scalar())

engine.dispose()
