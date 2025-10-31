from pyspark.sql import SparkSession
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.types import Integer, String, Date, Float

# Khởi tạo SparkSession
spark = SparkSession.builder \
    .appName("CustomerDataProcessing") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

# Đọc file CSV từ volume đã mount
df = spark.read.csv("/data/data.csv", header=True, inferSchema=True)

# Chuyển sang Pandas để xử lý
pdf = df.toPandas()

# Lọc dữ liệu: ví dụ lọc khách hàng có tuổi > 80
filtered = pdf[pdf['Age'] > 90]

# Kết nối PostgreSQL
engine = create_engine("postgresql+psycopg2://postgres:postgres@postgres:5432/sparkcontextdb")

# Ghi dữ liệu đã lọc vào bảng 'customers'

filtered.to_sql(
    "customers",
    engine,
    if_exists="replace",
    index=False,
    dtype={
        "PatientID": String,
        "Age": Integer,
        "Gender": String,
        "BloodPressure": String,
        "GlucoseLevel": Float,
        "Cholesterol": Float,
        "DiagnosisDate": Date,
        "Diagnosis": String
    }
)

# Dừng Spark
spark.stop()