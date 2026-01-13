from databricks.connect import DatabricksSession

#spark = DatabricksSession.builder.serverless().getOrCreate()
spark = DatabricksSession.builder.getOrCreate()

df = spark.read.table("samples.nyctaxi.trips").filter("pickup_zip=10001")
df.show(15)