import os
from decimal import Decimal
from hana_ml import ConnectionContext
from dotenv import load_dotenv
 
# -----------------------------
# Load environment variables from .env
# -----------------------------
load_dotenv()
 
HANA_HOST = os.getenv("HANA_HOST")
HANA_PORT = os.getenv("HANA_PORT")
HANA_USER = os.getenv("HANA_USER")
HANA_PASSWORD = os.getenv("HANA_PASSWORD")
 
# -----------------------------
# Connect to SAP HANA
# -----------------------------
conn = ConnectionContext(
    address=HANA_HOST,
    port=int(HANA_PORT),
    user=HANA_USER,
    password=HANA_PASSWORD,
    encrypt=True,
    sslValidateCertificate=False
)
 
print("Connected to SAP HANA successfully!")
 
# -----------------------------
# Read data from HANA
# -----------------------------
df = conn.sql("SELECT * FROM DEMO.EMPLOYEE_DATA").collect()
 
print("Before Update:")
print(df)
 
# -----------------------------
# Process & UPDATE back
# -----------------------------
if df.empty:
    print("Table is empty. Nothing to update.")
else:
    # Increase salary by 10%
    df["SALARY"] = df["SALARY"] * Decimal("1.10")
 
    cursor = conn.connection.cursor()
 
    for _, row in df.iterrows():
        cursor.execute(
            "UPDATE DEMO.EMPLOYEE_DATA SET SALARY = ? WHERE EMP_ID = ?",
            (row["SALARY"], row["EMP_ID"])
        )
 
    conn.connection.commit()
    cursor.close()
 
    print("Updated salaries in HANA successfully!")
 
# -----------------------------
# Close connection
# -----------------------------
conn.close()
 
 