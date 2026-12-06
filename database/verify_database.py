
import sqlite3

connection = sqlite3.connect(
    "database/infosys_company_intelligence.db"
)
cursor = connection.cursor()

print("=" * 50)
print("FINAL DATABASE VALIDATION")
print("=" * 50)

cursor.execute("""
SELECT name, designation, category, verification_status
FROM verified_executives
ORDER BY id
""")

records = cursor.fetchall()

for record in records:
    print("\nName:", record[0])
    print("Designation:", record[1])
    print("Category:", record[2])
    print("Status:", record[3])

print("\nTotal verified records:", len(records))

cursor.execute("PRAGMA integrity_check")
print("Database integrity:", cursor.fetchone()[0])

connection.close()

print("\nVALIDATION COMPLETED")

