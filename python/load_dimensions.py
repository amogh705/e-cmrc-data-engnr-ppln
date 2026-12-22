
import pandas as pd
from sqlalchemy import create_engine, URL

# MySQL connection
connection_url = URL.create(
    "mysql+pymysql",
    username="root",
    password="Amogh@123456",
    host="localhost",
    port=3306,
    database="ecommerce_db"
)

engine = create_engine(connection_url)

# Load customers
customers = pd.read_csv(
    "data/olist_customers_dataset.csv"
)

customers.to_sql(
    name="customers",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Customers loaded:", len(customers))

# Load products
products = pd.read_csv(
    "data/olist_products_dataset.csv"
)

products.to_sql(
    name="products",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Products loaded:", len(products))

print("Both datasets loaded successfully!")

engine.dispose()
