import pandas as pd
import sqlite3

csv_file_path = 'car_price_prediction.csv'
df = pd.read_csv(csv_file_path)
df = df.dropna()
df['Price'] = df['Price'].astype(float)

db_file_path = 'car_valuation_db.sqlite'
conn = sqlite3.connect(db_file_path)

table_name = 'Car_Data'
df.to_sql(
    name = table_name,
    con = conn,
    if_exists='replace',
    index=False
)

conn.close()
print(f"Successfully loaded {len(df)} rows into the {table_name} table in {db_file_path}")