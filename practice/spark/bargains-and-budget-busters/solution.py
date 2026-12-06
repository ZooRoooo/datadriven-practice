from pyspark.sql import functions as F

# 1. Select the 3 common columns from both tables and combine into one pool
combined_df = cloud_costs.select("region", "svc_name", "amount").unionByName(
  cost_allocs.select("region", "svc_name", "amount")
)

# 2. Filter out null amounts, group by region, and pick svc_name for max and min amount
result_df = (
  combined_df
  .filter(F.col("amount").isNotNull())
  .groupBy("region")
  .agg(
    F.max_by("svc_name", "amount").alias("most_expensive"),
    F.min_by("svc_name", "amount").alias("cheapest")
  )
  .orderBy("region")
)

result_df.show()
