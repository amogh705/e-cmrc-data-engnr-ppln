import pandas as pd

print("Pandas version:", pd.__version__)

orders = pd.read_csv(
    "data/olist_orders_dataset.csv"
)
#Display first 5 records
print(orders.head())

print("Total Orders:", len(orders))

print("Column Names:")
print(orders.columns)

print("\nDataset Shape:")
print(orders.shape)

#Check dataset information
print("\nDataset Information:")
print(orders.info())

#Checking missing values
print("\nMissing Values:")
print(orders.isnull().sum())

#Check duplicate records
print("Duplicate Orders:")
print(orders.duplicated().sum())

#check data types
print("Data Types:")
print(orders.dtypes)