from pyspark.sql import SparkSession

# Create Spark session
spark = SparkSession.builder \
    .appName("EcommerceDataEngineering") \
    .master("local[*]") \
    .getOrCreate()

# Read orders CSV
orders = spark.read.csv(
    "data/olist_orders_dataset.csv",
    header=True,
    inferSchema=True
)

# Display first 5 records
orders.show(5)

# Display total records
print("Total Orders:", orders.count())

# Display schema
orders.printSchema()

spark.stop()