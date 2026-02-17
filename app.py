
import os

import hana_ml

from hana_ml import ConnectionContext
 
# Read credentials from environment variables (will come from GitHub Secrets)

HANA_HOST = os.getenv("HANA_HOST")

HANA_PORT = os.getenv("HANA_PORT")

HANA_USER = os.getenv("HANA_USER")

HANA_PASSWORD = os.getenv("HANA_PASSWORD")
 
# Connect to HANA

conn = ConnectionContext(

    address=HANA_HOST,

    port=int(HANA_PORT),

    user=HANA_USER,

    password=HANA_PASSWORD

)
 
print("Connected to SAP HANA")
 
# Read table

df = conn.table("EMPLOYEE_DATA", schema="MYSCHEMA").collect()
 
print("Before Update:")

print(df)
 
# Increase salary by 10%

df["SALARY"] = df["SALARY"] * 1.10
 
# Write back to HANA

conn.sql("TRUNCATE TABLE MYSCHEMA.EMPLOYEE_DATA").collect()

conn.sql("INSERT INTO MYSCHEMA.EMPLOYEE_DATA SELECT * FROM :df").collect()
 
print("Updated salaries in HANA")

 