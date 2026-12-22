
import pandas as pd
from sqlalchemy import create_engine, URL

# Step 1: Read payments CSV
payments = pd.read_csv(
    "data/olist_order_payments_dataset.csv"
)

print("Total Payment Records:", len(payments))

# Step 2: Create MySQL connection
connection_url = URL.create(
    "mysql+pymysql",
    username="root",
    password="Amogh@123456",
    host="localhost",
    port=3306,
    database="ecommerce_db"
)

engine = create_engine(connection_url)

# Step 3: Load payments into MySQL
payments.to_sql(
    name="order_payments",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Payments data loaded successfully!")

# Step 4: Verify records
with engine.connect() as connection:
    result = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM order_payments"
    )
    print("Records in MySQL:", result.scalar())

engine.dispose()
