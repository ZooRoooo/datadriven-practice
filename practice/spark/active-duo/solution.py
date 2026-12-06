from pyspark.sql import functions as F

result_df = (
  users
  .join(transactions, on="user_id", how="left_semi")
  .join(user_sessions, on="user_id", how="left_semi")
  .select("username")
  .distinct()
  .orderBy(F.col("username").asc())
)
