from pyspark.sql import functions as F

# Step 1: Count unique sessions per user (NULL device_id rows are automatically kept)
user_activity = (
  user_sessions
  .filter(F.col("user_id").isNotNull())  # Optional: prevents a NULL user_id bucket
  .groupBy("user_id")
  .agg(F.countDistinct("session_id").alias("session_count"))
)

# Step 2: Group by activity level, count users, and sort lowest level first
df_result = (
  user_activity
  .groupBy("session_count")
  .agg(F.countDistinct("user_id").alias("user_count"))
  .orderBy("session_count")
)
