import sqlite3
import pandas as pd

conn = sqlite3.connect('car_valuation_db.sqlite')

query = """
SELECT
    Brand,
    COUNT(Brand) AS Number_of_Cars,
    ROUND(AVG(PRICE), 2) AS Average_Price
FROM Car_Data
GROUP BY 
    Brand
ORDER BY
    Number_of_Cars DESC
LIMIT 10
"""

df_summary = pd.read_sql_query(query, conn)
conn.close()

print(df_summary)

conn = sqlite3.connect('car_valuation_db.sqlite')
cursor = conn.cursor()

cleaning_query = """
SELECT COUNT(*), AVG(Price)
FROM Car_Data
WHERE Mileage = 0 OR Price < 500;
"""

cursor.execute(cleaning_query) 
bad_data_count, bad_data_avg_price = cursor.fetchone()

conn.close()

print(f"\nFound {bad_data_count} rows with suspicious data.")