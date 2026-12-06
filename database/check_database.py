
import sqlite3

conn = sqlite3.connect("database/infosys_company_intelligence.db")
cursor = conn.cursor()

tables = [
    "company_profile",
    "founders",
    "leadership",
    "services",
    "subsidiaries",
    "scraped_data",
    "keyword_analysis",
    "data_quality",
    "project_metadata"
]

print("\nDATABASE RECORD COUNT")
print("----------------------")

for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"{table}: {count} records")

conn.close()

