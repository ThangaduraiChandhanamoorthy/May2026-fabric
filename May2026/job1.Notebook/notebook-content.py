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

# CELL ********************

v_path="Files/sample_datasets/us_population_county_area.csv"
v_name="Population_2026"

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
