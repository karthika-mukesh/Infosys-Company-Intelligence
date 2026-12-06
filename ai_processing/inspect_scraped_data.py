
import pandas as pd

file_path = "data/raw/infosys_scraped_data.csv"

df = pd.read_csv(file_path)

print("\n========== DATASET OVERVIEW ==========")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\n========== COLUMN NAMES ==========")
for column in df.columns:
    print("-", column)

print("\n========== FIRST 3 RECORDS ==========")
for index, row in df.head(3).iterrows():
    print(f"\nRECORD {index + 1}")

    for column in df.columns:
        value = str(row[column])

        # Keep long webpage text manageable
        print(f"{column}: {value[:500]}")

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\nInspection completed.")
