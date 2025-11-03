import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col, window, avg
from pyspark.sql.types import StructType, StructField, DoubleType, IntegerType

# 1. Setup directories
os.makedirs("stream_data/output", exist_ok=True)
os.makedirs("stream_data/checkpoint", exist_ok=True)

# 2. Spark session
spark = SparkSession.builder \
    .appName("RealTime_Data_Pipeline") \
    .config("spark.driver.memory", "2g") \
    .master("local[*]") \
    .getOrCreate()

schema = StructType([
    StructField("sensor_id", IntegerType()),
    StructField("temperature", DoubleType()),
    StructField("humidity", DoubleType()),
    StructField("timestamp", DoubleType())
])

# 3. Stream reading
raw_df = spark.readStream.schema(schema).json("stream_data/input")

parsed_df = raw_df.withColumn("event_ts", col("timestamp").cast("timestamp"))

# 4. Aggregation
agg_df = parsed_df.groupBy(
    window(col("event_ts"), "1 minute"),
    col("sensor_id")
).agg(
    avg("temperature").alias("avg_temp"),
    avg("humidity").alias("avg_humidity")
)

# 5. Stream write to parquet
query = agg_df.writeStream \
    .outputMode("append") \
    .format("parquet") \
    .option("path", "stream_data/output") \
    .option("checkpointLocation", "stream_data/checkpoint") \
    .trigger(processingTime="30 seconds") \
    .start()

print("Streaming job started... Processing live sensor data...")
query.awaitTermination()
