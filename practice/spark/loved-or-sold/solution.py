from pyspark.sql import functions as F

# 1. Pre-aggregate revenue per product
tx_revenue = transactions.groupBy("product_id").agg(
  F.sum("total_amount").alias("product_revenue")
)

# 2. Join with products and keep only products that have a rating
rated_products = (
  products.filter(F.col("rating").isNotNull())
  .join(tx_revenue, on="product_id", how="left") # Use "left" if rated products with 0 sales should still count toward avg_rating
)

# 3. Group by category for final metrics
df_result = rated_products.groupBy("category").agg(
  F.avg("rating").alias("avg_rating"),
  F.sum("product_revenue").alias("total_revenue")
)

df_result.show()
