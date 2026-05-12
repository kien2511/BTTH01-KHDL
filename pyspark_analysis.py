from pyspark.sql import SparkSession
import pyspark.sql.functions as F
import time

start_time = time.time()

spark = SparkSession.builder \
    .appName("NYCTaxi_Local_Analysis") \
    .master("local[*]") \
    .config("spark.driver.memory", "4g") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

print("Đang đọc dữ liệu...")
sdf = spark.read.parquet(r"C:\taxi_project\yellow_tripdata_2024-01.parquet")

# Dùng unix_timestamp thay vì cast("long")
sdf = sdf.withColumn(
    "trip_duration_mins",
    (F.unix_timestamp("tpep_dropoff_datetime") -
     F.unix_timestamp("tpep_pickup_datetime")) / 60
).withColumn("pickup_hour", F.hour("tpep_pickup_datetime"))

sdf = sdf.filter((F.col("trip_duration_mins") > 0) & (F.col("total_amount") > 0))

hourly_stats = sdf.groupBy("pickup_hour").agg(
    F.round(F.mean("total_amount"), 2).alias("avg_revenue"),
    F.round(F.mean("trip_duration_mins"), 2).alias("avg_duration"),
    F.count("*").alias("total_trips")
).orderBy("pickup_hour")

print("\n===== KẾT QUẢ PYSPARK =====")
hourly_stats.show(24, truncate=False)

end_time = time.time()
print(f"Thời gian xử lý PySpark: {end_time - start_time:.2f} giây")

spark.stop()