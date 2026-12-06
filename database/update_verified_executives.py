
import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
db_path = Path("database/infosys_company_intelligence.db")
csv_path = Path("data/processed/verified_executives.csv")

# Check that both files exist
if not db_path.exists():
    raise FileNotFoundError(f"Database not found: {db_path}")

if not csv_path.exists():
    raise FileNotFoundError(f"CSV not found: {csv_path}")

# Read verified executive dataset
df = pd.read_csv(csv_path)

# Connect to existing database
connection = sqlite3.connect(db_path)
cursor = connection.cursor()

try:
    # Create a separate table.
    # Existing database tables will remain unchanged.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS verified_executives (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            designation TEXT NOT NULL,
            category TEXT,
            verification_status TEXT,
            source TEXT,
            source_type TEXT,
            reporting_period TEXT,
            extracted_on TEXT,
            UNIQUE(name, designation)
        )
    """)

    # Insert or update records
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO verified_executives (
                name, designation, category,
                verification_status, source,
                source_type, reporting_period, extracted_on
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(name, designation) DO UPDATE SET
                category = excluded.category,
                verification_status = excluded.verification_status,
                source = excluded.source,
                source_type = excluded.source_type,
                reporting_period = excluded.reporting_period,
                extracted_on = excluded.extracted_on
        """, (
            row["name"],
            row["designation"],
            row["category"],
            row["verification_status"],
            row["source"],
            row["source_type"],
            row["reporting_period"],
            row["extracted_on"]
        ))

    connection.commit()

    # Verify inserted records
    cursor.execute("""
        SELECT name, designation, category
        FROM verified_executives
        ORDER BY category, name
    """)

    records = cursor.fetchall()

    print("=" * 55)
    print("DATABASE UPDATE SUCCESSFUL")
    print("=" * 55)

    print("\nVerified leadership records:", len(records))

    for record in records:
        print(f"\nName: {record[0]}")
        print(f"Designation: {record[1]}")
        print(f"Category: {record[2]}")

    print("\nNew table: verified_executives")
    print("Existing database tables preserved.")

except Exception:
    connection.rollback()
    raise

finally:
    connection.close()
