
import pandas as pd
from pathlib import Path

input_file = Path("data/processed/verified_executives.csv")
output_file = Path("data/processed/executive_intelligence.csv")

if not input_file.exists():
    raise FileNotFoundError(f"Input file not found: {input_file}")

df = pd.read_csv(input_file)

def classify_role(designation):
    role = str(designation).lower()

    if "chief executive officer" in role:
        return "Executive Leadership"
    elif "chief financial officer" in role:
        return "Finance"
    elif "chief legal officer" in role or "compliance" in role:
        return "Legal and Compliance"
    elif "human resource" in role:
        return "Human Resources"
    elif "chairman" in role or "director" in role:
        return "Board Leadership"
    else:
        return "Other"

def create_summary(row):
    name = row["name"]
    designation = row["designation"]
    category = row["role_category"]

    return (
        f"{name} is listed in the FY2026 Infosys SEC filing "
        f"as {designation}. The record is classified under "
        f"{category}."
    )

def create_keywords(row):
    designation = str(row["designation"]).lower()
    keywords = []

    keyword_map = {
        "chief executive officer": "CEO",
        "managing director": "Management",
        "chief financial officer": "Finance",
        "chief legal officer": "Legal",
        "chief compliance officer": "Compliance",
        "human resource": "HR",
        "chairman": "Board",
        "director": "Governance"
    }

    for phrase, keyword in keyword_map.items():
        if phrase in designation:
            keywords.append(keyword)

    return ", ".join(keywords)

# Role categorisation
df["role_category"] = df["designation"].apply(classify_role)

# Generate factual, source-grounded summaries
df["executive_summary"] = df.apply(create_summary, axis=1)

# Extract role-related keywords
df["keywords"] = df.apply(create_keywords, axis=1)

# Record the processing method transparently
df["processing_method"] = "Rule-based NLP and template summarisation"

# Save enhanced dataset
df.to_csv(output_file, index=False, encoding="utf-8-sig")

print("=" * 55)
print("EXECUTIVE INTELLIGENCE PROCESSING COMPLETED")
print("=" * 55)

print("\nTotal records:", len(df))
print("\nRole category distribution:")
print(df["role_category"].value_counts().to_string())

print("\nEnhanced executive dataset:")
print(
    df[["name", "role_category", "keywords"]]
    .to_string(index=False)
)

print("\nSaved to:", output_file)
print("\nData processing completed successfully.")

