# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "86d7c885-dc84-4bd7-b561-73f70891ebbd",
# META       "default_lakehouse_name": "Dev_Bronze",
# META       "default_lakehouse_workspace_id": "97b6ba51-8fb9-4a53-9ce9-46cbb87c0047",
# META       "known_lakehouses": [
# META         {
# META           "id": "86d7c885-dc84-4bd7-b561-73f70891ebbd"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# Welcome to your new notebook
# Type here in the cell editor to add code!


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### This is my first notebook

# CELL ********************

print("Hi i am fabric")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************


# MARKDOWN ********************


# CELL ********************

# MAGIC %%sql


# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC show tables

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

%fs ls Files/images/taxi_zone_map_brooklyn.jpg

abfss://Production_Fabric@onelake.dfs.fabric.microsoft.com/Dev_Bronze.Lakehouse/Files/images/taxi_zone_map_brooklyn.jpg

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

#File systems comments

#if we want to access the file systems in fabric we have %fs or MSSparkutils.fs api 
#Below is list of commants we can use on top of file systems

#ls -- Listing files
#cp - Copying file
#MKdirs- creating directory
#MV - Moveing files
#head - reading data /reading header
#put - create new files
#append - Add data into existing files

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

mssparkutils.fs.help()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

%fs ls abfss://Production_Fabric@onelake.dfs.fabric.microsoft.com/Dev_Bronze.Lakehouse/Files/sample_datasets/city_safety_seattle.csv

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

mssparkutils.fs.ls ("Files/")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

mssparkutils.fs.cp("abfss://Production_Fabric@onelake.dfs.fabric.microsoft.com/Dev_Bronze.Lakehouse/Files/sample_datasets/city_safety_seattle.csv",

"abfss://Production_Fabric@onelake.dfs.fabric.microsoft.com/Dev_Bronze.Lakehouse/Files/Test/seattle.csv")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

mssparkutils.fs.rm("Files/Test",True)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

mssparkutils.fs.mkdirs("Files/Test")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

mssparkutils.fs.put("Files/Test/salple.txt","Hi This my first python txt file")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

mssparkutils.fs.append("Files/Test/salple.txt","This for append")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.read.text("Files/Test/salple.txt")
# df now is a Spark DataFrame containing text data from "Files/Test/salple.txt".
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_txt = spark.read.text("abfss://Production_Fabric@onelake.dfs.fabric.microsoft.com/Dev_Bronze.Lakehouse/Files/Test/salple.txt")
# df now is a Spark DataFrame containing text data from "Files/Test/salple.txt".
display(df_txt)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

#df.write.format("CSV").saveAsTable("Sample_csv")
#df.write.format("Json").saveAsTable("Sample_Json")
#df.write.format("orc").saveAsTable("Sample_Orc")
df.write.format("Delta").saveAsTable("Sample_Delta")


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC select * from green_tripdata_2017

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

Lakhouse support multiple language

1)Spark with pyspark,spark sql,R,Scala
2)File system opration
3)Tsql - Only delta table -- Read only

So lakehouse delta tables can be accessed in WH or Power BI using sql analytical end points


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

mssparkutils.fs.mv("abfss://Production_Fabric@onelake.dfs.fabric.microsoft.com/Dev_Bronze.Lakehouse/Files/sample_datasets/city_safety_seattle.csv","abfss://Production_Fabric@onelake.dfs.fabric.microsoft.com/Dev_Bronze.Lakehouse/Files/Image/city_safety_seattle.csv")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

#Note book parameter

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# PARAMETERS CELL ********************

v_path="abfss://Production_Fabric@onelake.dfs.fabric.microsoft.com/Dev_Bronze.Lakehouse/Files/sample_datasets/us_population_county_area.csv"
v_name="Population"

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df=spark.read.csv(v_path,header=True,inferSchema=True)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df.write.format("delta").mode("overwrite").saveAsTable(v_name)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

#Data warehouse (Table)
structure data and use dfor analtical use case

Table - ACID Property
     

 #Data Lake

 Datawarehouse+Lakehouse 


 Structure data -- CSV,Other delimeter files

 Semi structure -- Json,XML,bigdata ,parue

 Unstructure data - text,images, videos, Audios    

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

#DataFram Features

#DataFram is atwo dimesnsional labled data structure with column of different data type ,commonly used in data analysis and manipulation 

#df.spark.sql("select * from table name")


df.spark.table ("Table name")

display (df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.read.format("csv").option("header","true").load("Files/sample_datasets/city_safety_seattle.csv")
# df now is a Spark DataFrame containing CSV data from "Files/sample_datasets/city_safety_seattle.csv".
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

#Data frame feature

# Datafram is a two dimensional , labled data structure

#a=10,120,277,366,3777,
#b=5,16,16,18
#a+b

df=spark.sql("select * from green_tripdata_2017")

display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df=spark.table("green_tripdata_2017")
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC select * from green_tripdata_2017

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Create data fram for file 

df_csv=spark.read.csv("Files/July 2016.csv",header=True,inferSchema=True,nullValue="null")
display(df_csv)

#by default every column datatype is string


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_csv.printSchema()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

spark.sql("SELECT CURRENT_DATE()").show()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# How to dispaly metadata from datafram

df.columns--it will display/get column
df.dtypes -- it will dispaly /get column name with data type
df.schema - it will dispaly pyspark internal schema
df.printschema-- it will print the schema 

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_csv.columns

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_csv.dtypes

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_csv.schema

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_csv.printSchema

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

#How to display data from datafram
* df.show() -- datafram functions
*df.collect
*df.count
*display(df)-- notebook function






# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_csv.show(10)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_csv.collect()[2]

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_csv.count()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(df_csv.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_csv.isEmpty()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

help(df_csv.isEmpty)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

print("Hi This my python notebook")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

var=len("Hi this my python notebook")
print(f"Hi there are {var} charcters")


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.types import *## StructType,StructField

#pyspark--Library
#sql-module
#Types-- class
#inside class it can have functions/methods

df_sc = StructType([StructField('TransDate', StringType(), True),
 StructField('Account', IntegerType(), True), 
 StructField('Customer', StringType(), True),
  StructField('Department', IntegerType(), True), 
  StructField('Amount', IntegerType(), True)])

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df=spark.read.csv("Files/July 2016.csv",schema=df_sc,nullValue="null")

#df.dtypes

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT current_date,current_timestamp

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

#Changing Data Type
#Type casting - changing data type
#df.withColumn  ---Adding new column or changing datatype / Type casting


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


from pyspark.sql.functions import *

df1=df.withColumn("TransDate",col("TransDate").cast(DateType()))
#df1.dtypes

display(df1)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df2= df.withColumn("TransactionDate",to_date(col("TransDate"),"dd-MMM-yy"))
#display(df2)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
