
import sqlite3
import pandas as pd
from pathlib import Path
from datetime import datetime

# Project folders
BASE_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DATABASE_DIR = BASE_DIR / "database"

DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DATABASE_DIR / "infosys_company_intelligence.db"

# Processed CSV files and their database table names
files = {
    "company_profile": "cleaned_company_profile.csv",
    "founders": "cleaned_founders.csv",
    "leadership": "cleaned_leadership.csv",
    "services": "cleaned_services.csv",
    "subsidiaries": "cleaned_subsidiaries.csv",
    "scraped_data": "classified_scraped_data.csv",
    "keyword_analysis": "keyword_analysis.csv",
    "data_quality": "data_quality_report.csv"
}

# Connect to SQLite database
connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()

print("\nINFOSYS DATABASE CREATION")
print("=" * 45)

loaded_tables = []

for table_name, file_name in files.items():

    file_path = PROCESSED_DIR / file_name

    if file_path.exists():

        try:
            df = pd.read_csv(file_path)

            df.to_sql(
                table_name,
                connection,
                if_exists="replace",
                index=False
            )

            loaded_tables.append(table_name)

            print(
                f"SUCCESS: {table_name} "
                f"({len(df)} records)"
            )

        except Exception as error:
            print(f"ERROR loading {file_name}: {error}")

    else:
        print(f"SKIPPED: {file_name} not found")

# Create project metadata table
cursor.execute("""
CREATE TABLE IF NOT EXISTS project_metadata (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_name TEXT,
    company_name TEXT,
    created_at TEXT,
    database_version TEXT
)
""")

cursor.execute("""
INSERT INTO project_metadata
(project_name, company_name, created_at, database_version)
VALUES (?, ?, ?, ?)
""", (
    "Stage-X Company Intelligence",
    "Infosys",
    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "1.0"
))

connection.commit()

# Display all database tables
cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type = 'table'
ORDER BY name
""")

tables = cursor.fetchall()

print("\nDATABASE TABLES")
print("=" * 45)

for table in tables:
    table_name = table[0]

    cursor.execute(f'SELECT COUNT(*) FROM "{table_name}"')
    count = cursor.fetchone()[0]

    print(f"{table_name}: {count} records")

# Final verification
print("\nDATABASE SUMMARY")
print("=" * 45)
print("Database location:", DB_PATH)
print("Tables created:", len(tables))
print("CSV tables loaded:", len(loaded_tables))

connection.close()

print("\nDATABASE CREATION COMPLETED!")
