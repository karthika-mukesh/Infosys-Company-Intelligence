import sqlite3
import pandas as pd
from pathlib import Path

db_file = Path("database/infosys_company_intelligence.db")
csv_file = Path("data/processed/executive_intelligence.csv")

if not db_file.exists():
    raise FileNotFoundError(f"Database not found: {db_file}")

if not csv_file.exists():
    raise FileNotFoundError(f"Executive dataset not found: {csv_file}")

df = pd.read_csv(csv_file)

with sqlite3.connect(db_file) as connection:
    df.to_sql(
        "executive_intelligence",
        connection,
        if_exists="replace",
        index=False
    )

    count = pd.read_sql_query(
        "SELECT COUNT(*) AS total FROM executive_intelligence",
        connection
    ).iloc[0]["total"]

    print("EXECUTIVE INTELLIGENCE DATABASE UPDATE SUCCESSFUL")
    print("Table: executive_intelligence")
    print("Records inserted:", count)

    preview = pd.read_sql_query(
        "SELECT name, designation, role_category, keywords "
        "FROM executive_intelligence",
        connection
    )

    print("\nDATABASE RECORDS:")
    print(preview.to_string(index=False))

print("\nExisting database file preserved.")