
import pandas as pd
from pathlib import Path
from datetime import date

# Project paths
output_folder = Path("data/processed")
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "verified_executives.csv"

# SEC filing used as the primary source
source_url = (
    "https://www.sec.gov/Archives/edgar/data/"
    "1067491/000119312526270520/infy-20260331.htm"
)

# Executive and board details identified in the filing
executives = [
    {
        "name": "Salil Parekh",
        "designation": "Chief Executive Officer and Managing Director",
        "category": "Executive",
        "verification_status": "Verified in FY2026 SEC filing",
        "source": source_url
    },
    {
        "name": "Jayesh Sanghrajka",
        "designation": "Chief Financial Officer",
        "category": "Executive",
        "verification_status": "Verified in FY2026 SEC filing",
        "source": source_url
    },
    {
        "name": "Inderpreet Sawhney",
        "designation": "Chief Legal Officer and Chief Compliance Officer",
        "category": "Executive",
        "verification_status": "Verified in FY2026 SEC filing",
        "source": source_url
    },
    {
        "name": "Shaji Mathew",
        "designation": "Chief Human Resources Officer",
        "category": "Executive",
        "verification_status": "Verified in FY2026 SEC filing",
        "source": source_url
    },
    {
        "name": "Nandan M. Nilekani",
        "designation": "Non-executive, Non-Independent Chairman",
        "category": "Board",
        "verification_status": "Verified in FY2026 SEC filing",
        "source": source_url
    }
]

df = pd.DataFrame(executives)

# Add source and project metadata
df["source_type"] = "SEC Form 20-F"
df["reporting_period"] = "FY2026"
df["extracted_on"] = date.today().isoformat()

# Basic data quality checks
df["name"] = df["name"].str.strip()
df["designation"] = df["designation"].str.strip()

df = df.drop_duplicates(subset=["name", "designation"])

assert df["name"].notna().all()
assert df["designation"].notna().all()

# Save dataset
df.to_csv(output_file, index=False, encoding="utf-8-sig")

print("=" * 55)
print("VERIFIED EXECUTIVE DATASET CREATED")
print("=" * 55)

print("\nTotal verified records:", len(df))
print("\nExecutive and board details:")
print(df[["name", "designation", "category"]].to_string(index=False))

print("\nSaved to:", output_file)
print("\nData quality check: PASSED")
