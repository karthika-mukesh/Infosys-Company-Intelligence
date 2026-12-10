
import pandas as pd
from pathlib import Path
from urllib.parse import quote_plus

BASE_DIR = Path(__file__).resolve().parent

FILE = BASE_DIR / "data" / "processed" / "executive_intelligence.csv"

if not FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {FILE}")

df = pd.read_csv(FILE)

# Preserve original dataset
backup = FILE.with_name("executive_intelligence_backup.csv")
df.to_csv(backup, index=False)

# Generate LinkedIn people-search URLs
df["linkedin_search_url"] = df["name"].apply(
    lambda name:
    "https://www.linkedin.com/search/results/people/?keywords="
    + quote_plus(str(name) + " Infosys")
)

df.to_csv(FILE, index=False)

print("LinkedIn search integration completed!")
print("Executive records:", len(df))
print(df[["name", "linkedin_search_url"]].to_string(index=False))
print("Backup created:", backup)
