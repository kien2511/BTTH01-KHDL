import pandas as pd
import time

start_time = time.time()

file_path = r"C:\taxi_project\yellow_tripdata_2024-01.parquet"
print("Đang đọc dữ liệu...")
pdf = pd.read_parquet(file_path)
print(f"Đã đọc xong: {len(pdf):,} dòng")

pdf['trip_duration_mins'] = (
    pdf['tpep_dropoff_datetime'] - pdf['tpep_pickup_datetime']
).dt.total_seconds() / 60
pdf['pickup_hour'] = pdf['tpep_pickup_datetime'].dt.hour
pdf = pdf[(pdf['trip_duration_mins'] > 0) & (pdf['total_amount'] > 0)]

hourly_stats = pdf.groupby('pickup_hour').agg(
    avg_revenue=('total_amount', 'mean'),
    avg_duration=('trip_duration_mins', 'mean'),
    total_trips=('VendorID', 'count')
).reset_index().sort_values('pickup_hour')

end_time = time.time()
print("\n===== KẾT QUẢ PANDAS =====")
print(hourly_stats.to_string())
print(f"\nThời gian xử lý: {end_time - start_time:.2f} giây")