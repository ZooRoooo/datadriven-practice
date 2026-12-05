from pyspark.sql  import functions as F


result_dp=search_queries.select("query_id",
  
F.ltrim("search_term").alias("search_term")).show()
