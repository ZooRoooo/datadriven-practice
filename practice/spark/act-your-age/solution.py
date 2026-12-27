from pyspark.sql import functions as F

join_df=ad_impressions.join(users,"user_id","inner")

result_df=(
join_df
  .filter(F.col("age_bucket").isNotNull())
  .groupBy("age_bucket")
                  .agg(
                    F.sum("revenue").alias("total_revenue")
                  )
                    .orderBy(F.col("total_revenue").desc())
                    
)           
result_df.show()
