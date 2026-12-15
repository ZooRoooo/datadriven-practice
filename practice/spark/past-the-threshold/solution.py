from pyspark.sql import functions as F
df_join=user_sessions.join(users,"user_id","inner")
df_result=(
        df_join.groupBy("user_id","username")
        .agg(F.countDistinct("session_id").alias("session_count"))
        .filter(F.col("session_count")>3)
        .select("user_id","session_count")
  )
