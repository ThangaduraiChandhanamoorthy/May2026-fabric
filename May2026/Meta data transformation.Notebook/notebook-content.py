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

# #### Meat data Transformation
# * Adding / Rename column --- df.withColumn
# * Renaming column -  df.withcolumnrenames
# * drop or remove column --- df.drop
# * Renaming all the column -- df.toDF()

# CELL ********************

df=spark.read.csv("Files/July 2016.csv",header=True,inferSchema=True)
#display(df)
df.dtypes

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC SELECT current_date,current_timestamp

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import *
df1=(df.withColumn("Createddate",current_date())
.withColumn("Created_by",lit("Raja"))
.withColumnRenamed("Account","Account value")
.withColumn("TransDate",to_date("TransDate","dd-MMM-yy"))
)

#display(df1)

df2=df1.toDF("Trans","Account","Cus","Dep","Amo","Create")

display(df2)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# #### Data Transformation
# 
# * Removing naull rows --- df.dropna
# * Removing duplicat row -- df.drop_duplicates or dropduplicate
# * filter data -- df.filter() or df.where
# * selecting required columns -- df.select()
# * selecting required columns with SQL based expressions ---df.selectExp()
# * Converting or filling null values --df.fillna
# * grouping data --- df.groupBy(), agg(min(),max(),count(),avg(),sum())
# * sorting or orderby --- df.orderby()-- df.sort_array
# * Merging data frames -- df.joins
# * or decreasing no of partitions df.repartition/df.coalesce

# CELL ********************


#df_new=df.drop("TransDate","Account"). select ("Customer")
#display(df_new)

df_new1=df.dropna(subset="TransDate").drop_duplicates(["Account"])
#display(df_new1.sort("Amount",ascending=False))


# Replace null value

df_new2=df_new1.fillna({"TransDate":"01-01-2026","Amount":"0"})

display(df_new2)



# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# # Core Python
# 
# * Variables
# * Collections -- list[], Tubles(),sets{},dict{key:Value}
# * loops -- For loop or while LookupError
# * Functions 
