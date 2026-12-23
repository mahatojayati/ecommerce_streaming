from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("EcommerceStreamingTest")
    .master("local[*]")
    .getOrCreate()
)

print("Spark Version:", spark.version)

data = [
    (1, "ORD001", 10000),
    (2, "ORD002", 15000),
    (3, "ORD003", 8000)
]

df = spark.createDataFrame(
    data,
    ["id", "order_id", "amount"]
)

df.show()

spark.stop()