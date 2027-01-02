from pyspark.sql import functions as F

df_result = (
  err_tracks
  .filter(F.col("err_type").isNotNull() & F.col("count").isNotNull())
  
  .withColumn(
    "severity_label",
    F.when(F.col("count") == 0, "NONE")
     .when(F.col("count").between(1, 5), "LOW")
     .when(F.col("count").between(6, 20), "MODERATE")
     .when(F.col("count").between(21, 50), "HIGH")
     .otherwise("CRITICAL")
  )
  .select("err_type", "severity_label")
)

df_result.show()
