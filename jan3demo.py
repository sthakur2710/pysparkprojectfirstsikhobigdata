from pyspark.sql import  SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName('pyspark').getOrCreate()

data=[
    ("one","two"),("three","four")
]

columns = ["id","name"]


df = spark.createDataFrame(data, columns)
df.printSchema()


print("hello world")