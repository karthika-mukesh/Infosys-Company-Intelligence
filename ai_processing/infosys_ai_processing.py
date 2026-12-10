
import pandas as pd
import re
from pathlib import Path
from collections import Counter

# ==========================================
# STAGE 3: AI-ASSISTED DATA PROCESSING
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

print("\n======================================")
print("INFOSYS AI-ASSISTED DATA PROCESSING")
print("======================================")

# ==========================================
# 1. LOAD DATASETS
# ==========================================

def load_csv(filename):

    path = RAW_DIR / filename

    if path.exists():
        df = pd.read_csv(path)
        print(f"Loaded: {filename} | Rows: {len(df)}")
        return df

    print(f"File not found: {filename}")
    return pd.DataFrame()


company = load_csv("company_profile.csv")
founders = load_csv("founders.csv")
leadership = load_csv("leadership.csv")
services = load_csv("services.csv")
subsidiaries = load_csv("subsidiaries.csv")
scraped = load_csv("infosys_scraped_data.csv")

# ==========================================
# 2. TEXT CLEANING
# ==========================================

def clean_text(value):

    if pd.isna(value):
        return ""

    value = str(value)

    value = re.sub(r"<[^>]+>", " ", value)
    value = re.sub(r"\s+", " ", value)

    return value.strip()


for df in [company, founders, leadership,
           services, subsidiaries]:

    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].apply(clean_text)

if not scraped.empty:

    for column in scraped.select_dtypes(include="object").columns:
        scraped[column] = scraped[column].apply(clean_text)

# ==========================================
# 3. REMOVE DUPLICATES
# ==========================================

def remove_duplicates(df, name):

    if df.empty:
        return df

    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    print(
        f"{name}: Removed {before - after} duplicates"
    )

    return df


company = remove_duplicates(company, "Company")
founders = remove_duplicates(founders, "Founders")
leadership = remove_duplicates(leadership, "Leadership")
services = remove_duplicates(services, "Services")
subsidiaries = remove_duplicates(subsidiaries, "Subsidiaries")
scraped = remove_duplicates(scraped, "Scraped data")

# ==========================================
# 4. HANDLE MISSING VALUES
# ==========================================

def handle_missing(df):

    if df.empty:
        return df

    for column in df.columns:

        if df[column].dtype == "object":
            df[column] = df[column].fillna("Not Available")

        else:
            df[column] = df[column].fillna(0)

    return df


company = handle_missing(company)
founders = handle_missing(founders)
leadership = handle_missing(leadership)
services = handle_missing(services)
subsidiaries = handle_missing(subsidiaries)
scraped = handle_missing(scraped)

# ==========================================
# 5. AI-ASSISTED TEXT CLASSIFICATION
# ==========================================

categories = {
    "Artificial Intelligence": [
        "artificial intelligence", "ai", "machine learning",
        "generative ai", "topaz"
    ],

    "Cloud Computing": [
        "cloud", "cobalt", "cloud computing"
    ],

    "Data Analytics": [
        "data analytics", "data science",
        "analytics", "data management"
    ],

    "Cybersecurity": [
        "cybersecurity", "security", "cyber security"
    ],

    "Consulting": [
        "consulting", "business consulting",
        "strategy"
    ],

    "Digital Transformation": [
        "digital transformation", "digital services",
        "digital commerce"
    ],

    "Software Engineering": [
        "software engineering", "application development",
        "software development"
    ],

    "Banking Technology": [
        "banking", "finacle", "financial services"
    ]
}


def classify_text(text):

    text = str(text).lower()

    matches = []

    for category, keywords in categories.items():

        for keyword in keywords:

            if keyword in text:
                matches.append(category)
                break

    if matches:
        return ", ".join(matches)

    return "Other / Unclassified"


# Classify services

if not services.empty:

    services["ai_category"] = services[
        "service_category"
    ].apply(classify_text)

    services["classification_method"] = "Rule-based NLP"


# Classify scraped pages

# Process scraped data safely
if not scraped.empty:

    def get_text_column(df, column):
        if column in df.columns:
            return df[column].fillna("").astype(str)
        return pd.Series("", index=df.index)

    scraped["combined_text"] = (
        get_text_column(scraped, "page_title") + " " +
        get_text_column(scraped, "meta_description") + " " +
        get_text_column(scraped, "h1_heading") + " " +
        get_text_column(scraped, "page_text")
    )

    scraped["combined_text"] = scraped["combined_text"].str.strip()

else:
    scraped["combined_text"] = pd.Series(dtype=str)

    scraped["ai_category"] = scraped[
        "combined_text"
    ].apply(classify_text)

    scraped["classification_method"] = "Rule-based NLP"

# ==========================================
# 6. KEYWORD EXTRACTION
# ==========================================

stopwords = {
    "the", "and", "for", "with", "from", "this",
    "that", "are", "was", "were", "has", "have",
    "its", "our", "their", "will", "can", "into",
    "about", "more", "your", "you", "all", "not",
    "company", "infosys", "services", "business"
}


def extract_keywords(text):

    words = re.findall(
        r"\b[a-zA-Z]{3,}\b",
        str(text).lower()
    )

    words = [
        word for word in words
        if word not in stopwords
    ]

    return Counter(words)


all_text = ""

if not scraped.empty:
    all_text += " ".join(
        scraped["combined_text"].astype(str)
    )

if not services.empty:
    all_text += " ".join(
        services["product_or_service"].astype(str)
    )

keyword_counts = extract_keywords(all_text)

keyword_df = pd.DataFrame(
    keyword_counts.most_common(30),
    columns=["keyword", "frequency"]
)

# ==========================================
# 7. DATA QUALITY REPORT
# ==========================================

datasets = {
    "company_profile": company,
    "founders": founders,
    "leadership": leadership,
    "services": services,
    "subsidiaries": subsidiaries,
    "scraped_data": scraped
}

quality_records = []

for name, df in datasets.items():

    if df.empty:
        continue

    quality_records.append({
        "dataset": name,
        "total_records": len(df),
        "total_columns": len(df.columns),
        "missing_values": int(df.isin(
            ["", "Not Available"]
        ).sum().sum()),
        "duplicate_records": int(df.duplicated().sum())
    })

quality_df = pd.DataFrame(quality_records)

# ==========================================
# 8. GENERATE COMPANY SUMMARY
# ==========================================

company_name = "Infosys Limited"

if not company.empty:
    company_name = company.iloc[0].get(
        "company_name", company_name
    )

summary = [
    f"Company Intelligence Report: {company_name}",
    "",
    f"Total founders recorded: {len(founders)}",
    f"Total leadership records: {len(leadership)}",
    f"Total services recorded: {len(services)}",
    f"Total associated entities recorded: {len(subsidiaries)}",
    f"Total successfully scraped pages: "
    f"{(scraped.get('scraping_status', pd.Series(dtype=str)) == 'Success').sum()}",
    "",
    "Top keywords identified:"
]

for keyword, count in keyword_counts.most_common(10):
    summary.append(f"{keyword}: {count}")

summary_text = "\n".join(summary)

# ==========================================
# 9. SAVE PROCESSED DATASETS
# ==========================================

output_datasets = {
    "cleaned_company_profile.csv": company,
    "cleaned_founders.csv": founders,
    "cleaned_leadership.csv": leadership,
    "cleaned_services.csv": services,
    "cleaned_subsidiaries.csv": subsidiaries,
    "classified_scraped_data.csv": scraped,
    "keyword_analysis.csv": keyword_df,
    "data_quality_report.csv": quality_df
}

for filename, df in output_datasets.items():

    if not df.empty:

        df.to_csv(
            PROCESSED_DIR / filename,
            index=False,
            encoding="utf-8-sig"
        )

        print("Saved:", filename)

# ==========================================
# 10. SAVE COMPANY INTELLIGENCE REPORT
# ==========================================

report_path = PROCESSED_DIR / "company_intelligence_report.txt"

with open(report_path, "w", encoding="utf-8") as file:
    file.write(summary_text)

print("\n======================================")
print(summary_text)
print("======================================")

print("\nSTAGE 3 PROCESSING COMPLETED!")
print("Output folder: data/processed")
