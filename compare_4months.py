import pandas as pd
import time
from pyspark.sql import SparkSession
import pyspark.sql.functions as F

# ========== PANDAS ==========
print("=" * 50)
print("PANDAS — Đọc 4 tháng")
print("=" * 50)
start = time.time()

dfs = []
for m in ["01", "02", "03", "04"]:
    df = pd.read_parquet(rf"C:\taxi_project\yellow_tripdata_2024-{m}.parquet")
    dfs.append(df)
    print(f"  Tháng {m}: {len(df):,} dòng")

pdf = pd.concat(dfs, ignore_index=True)
print(f"\nTổng: {len(pdf):,} dòng")

pdf['trip_duration_mins'] = (
    pdf['tpep_dropoff_datetime'] - pdf['tpep_pickup_datetime']
).dt.total_seconds() / 60
pdf['pickup_hour'] = pdf['tpep_pickup_datetime'].dt.hour
pdf = pdf[(pdf['trip_duration_mins'] > 0) & (pdf['total_amount'] > 0)]

hourly_pandas = pdf.groupby('pickup_hour').agg(
    avg_revenue=('total_amount', 'mean'),
    avg_duration=('trip_duration_mins', 'mean'),
    total_trips=('VendorID', 'count')
).reset_index().sort_values('pickup_hour')

pandas_time = time.time() - start
print(f"\nThời gian Pandas: {pandas_time:.2f} giây")
print(hourly_pandas.to_string())

# ========== PYSPARK ==========
print("\n" + "=" * 50)
print("PYSPARK — Đọc 4 tháng")
print("=" * 50)
start = time.time()

spark = SparkSession.builder \
    .appName("NYCTaxi_4months") \
    .master("local[*]") \
    .config("spark.driver.memory", "4g") \
    .getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

files = [
    r"C:\taxi_project\yellow_tripdata_2024-01.parquet",
    r"C:\taxi_project\yellow_tripdata_2024-02.parquet",
    r"C:\taxi_project\yellow_tripdata_2024-03.parquet",
    r"C:\taxi_project\yellow_tripdata_2024-04.parquet",
]
sdf = spark.read.parquet(*files)
print(f"Tổng dòng: {sdf.count():,}")

sdf = sdf.withColumn(
    "trip_duration_mins",
    (F.unix_timestamp("tpep_dropoff_datetime") -
     F.unix_timestamp("tpep_pickup_datetime")) / 60
).withColumn("pickup_hour", F.hour("tpep_pickup_datetime"))

sdf = sdf.filter((F.col("trip_duration_mins") > 0) & (F.col("total_amount") > 0))

hourly_spark = sdf.groupBy("pickup_hour").agg(
    F.round(F.mean("total_amount"), 2).alias("avg_revenue"),
    F.round(F.mean("trip_duration_mins"), 2).alias("avg_duration"),
    F.count("*").alias("total_trips")
).orderBy("pickup_hour")

hourly_spark.show(24, truncate=False)
spark_time = time.time() - start

print(f"Thời gian PySpark: {spark_time:.2f} giây")
print(f"\nTỷ lệ: Pandas {'nhanh' if pandas_time < spark_time else 'chậm'} hơn PySpark {abs(spark_time/pandas_time):.1f}x")

spark.stop()