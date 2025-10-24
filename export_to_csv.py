import sqlite3
import pandas as pd
import os

# Database file
db_path = "pos_system.db"

# Folder to save CSVs
export_folder = "exported_csv"
os.makedirs(export_folder, exist_ok=True)

# Connect to the database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Get all table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("📦 Exporting tables to CSV...\n")

for table_name in tables:
    table = table_name[0]
    df = pd.read_sql_query(f"SELECT * FROM {table}", conn)
    csv_path = os.path.join(export_folder, f"{table}.csv")
    df.to_csv(csv_path, index=False)
    print(f"✅ {table} exported to {csv_path}")

conn.close()
print("\n🎉 All tables have been exported successfully!")
