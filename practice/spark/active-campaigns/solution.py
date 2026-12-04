from pyspark.sql import functions as F

active_campaigns = (
  ad_impressions.groupBy("ad_campaign")
  .agg(
    F.count("*").alias("impressions_served"),
    F.coalesce(F.sum("revenue"), F.lit(0.0)).alias("total_revenue"),
    F.round(F.avg(F.col("clicked").cast("double")) * 100, 1).alias("ctr_pct"),
  )
  .filter(F.col("impressions_served") > 15)
  .orderBy(F.desc("ctr_pct"), F.desc("impressions_served"))
)
