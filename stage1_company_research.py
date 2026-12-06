
import pandas as pd
from pathlib import Path
from datetime import date

# ==========================================
# STAGE 1: INFOSYS COMPANY RESEARCH
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
RESEARCH_DIR = BASE_DIR / "research"

for folder in [RAW_DIR, PROCESSED_DIR, RESEARCH_DIR]:
    folder.mkdir(parents=True, exist_ok=True)

TODAY = date.today().isoformat()

# ==========================================
# 1. COMPANY PROFILE
# ==========================================

company_data = [
    {
        "company_name": "Infosys Limited",
        "founded_year": 1981,
        "founding_capital": "US$250",
        "country": "India",
        "headquarters": "Bengaluru",
        "state": "Karnataka",
        "industry": "Information Technology",
        "business_domain": "IT Services and Consulting",
        "company_type": "Public Limited Company",
        "stock_symbol": "INFY",
        "website": "https://www.infosys.com/",
        "linkedin": "https://www.linkedin.com/company/infosys/",
        "description": "Global IT services and consulting company",
        "research_date": TODAY,
        "source": "https://www.infosys.com/about/overview.html"
    }
]

# ==========================================
# 2. FOUNDERS
# ==========================================

founders_data = [
    ["N.R. Narayana Murthy", "Founder"],
    ["Nandan M. Nilekani", "Co-founder"],
    ["S. Gopalakrishnan", "Co-founder"],
    ["S.D. Shibulal", "Co-founder"],
    ["K. Dinesh", "Co-founder"],
    ["N.S. Raghavan", "Co-founder"],
    ["Ashok Arora", "Co-founder"]
]

founders = [
    {
        "person_name": name,
        "founder_role": role,
        "company": "Infosys Limited",
        "source": "https://www.infosys.com/about/management-profiles/founders.html",
        "research_date": TODAY
    }
    for name, role in founders_data
]

# ==========================================
# 3. LEADERSHIP
# ==========================================

leadership_data = [
    ["Nandan M. Nilekani", "Co-founder and Chairman"],
    ["Salil Parekh", "CEO and Managing Director"],
    ["Ashiss Kumar Dash", "CEO Designate"],
    ["Jayesh Sanghrajka", "Chief Financial Officer"],
    ["Inderpreet Sawhney", "Chief Legal Officer and Chief Compliance Officer"],
    ["Shaji Mathew", "Chief Human Resources Officer"],
    ["Dinesh Rao", "Chief Delivery Officer"],
    ["Sumit Virmani", "Chief Marketing Officer"],
    ["Anand Swaminathan", "EVP and Global Head - Communications, Media and Technology"],
    ["Arun Hoskere", "EVP and Global Head - Business Strategy"],
    ["Dennis Gada", "EVP and Global Head - Banking and Financial Services"],
    ["Jasmeet Singh", "EVP and Global Head - Manufacturing"],
    ["Karmesh Vaswani", "EVP and Global Head - Consumer Goods, Retail and Logistics"],
    ["Mitrankur Majumdar", "EVP and Global Head - Services, Utilities, Resources and Energy"],
    ["Satish H. C.", "EVP and Chief Delivery Officer"]
]

leadership = [
    {
        "person_name": name,
        "designation": designation,
        "company": "Infosys Limited",
        "verification_status": "Preliminary - verify against current official profile",
        "source": "https://www.infosys.com/about/management-profiles/executive-committee.html",
        "research_date": TODAY
    }
    for name, designation in leadership_data
]

# ==========================================
# 4. SERVICES AND PRODUCTS
# ==========================================

services_data = [
    ["Artificial Intelligence", "Infosys Topaz"],
    ["Cloud Computing", "Infosys Cobalt"],
    ["Banking Software", "Infosys Finacle"],
    ["Enterprise Software", "EdgeVerve"],
    ["Digital Commerce", "Infosys Equinox"],
    ["Cybersecurity", "Cyber Security Services"],
    ["Engineering", "Engineering Services"],
    ["Automation", "Digital Process Automation"],
    ["Business Consulting", "Consulting Services"],
    ["Business Process Management", "Infosys BPM"],
    ["Learning and Training", "Infosys Wingspan"],
    ["Application Services", "Application Development and Maintenance"]
]

services = [
    {
        "service_category": category,
        "product_or_service": product,
        "company": "Infosys Limited",
        "source": "https://www.infosys.com/",
        "research_date": TODAY
    }
    for category, product in services_data
]

# ==========================================
# 5. SUBSIDIARIES AND RELATED BUSINESSES
# ==========================================

subsidiaries_data = [
    ["EdgeVerve Systems Limited", "Subsidiary - verify ownership"],
    ["Infosys BPM Limited", "Subsidiary - verify ownership"],
    ["Infosys Public Services Inc.", "Subsidiary - verify ownership"],
    ["Infosys Consulting Holding AG", "Related entity - verify"],
    ["InSemi Technology Pvt. Ltd.", "Related entity - verify"],
    ["in-tech", "Related entity - verify"],
    ["Panaya Inc.", "Related entity - verify"]
]

subsidiaries = [
    {
        "entity_name": name,
        "relationship_type": relationship,
        "parent_company": "Infosys Limited",
        "source": "https://www.infosys.com/about/subsidiaries.html",
        "research_date": TODAY
    }
    for name, relationship in subsidiaries_data
]

# ==========================================
# 6. SOURCE REGISTER
# ==========================================

sources_data = [
    ["Company Overview", "https://www.infosys.com/about/overview.html"],
    ["Company History", "https://www.infosys.com/about/history.html"],
    ["Founders", "https://www.infosys.com/about/management-profiles/founders.html"],
    ["Management Profiles", "https://www.infosys.com/about/management-profiles.html"],
    ["Executive Committee", "https://www.infosys.com/about/management-profiles/executive-committee.html"],
    ["Subsidiaries", "https://www.infosys.com/about/subsidiaries.html"],
    ["Investor Relations", "https://www.infosys.com/investors.html"],
    ["Alliances", "https://www.infosys.com/about/alliances.html"]
]

sources = [
    {
        "source_name": name,
        "source_url": url,
        "source_type": "Official Website",
        "research_date": TODAY
    }
    for name, url in sources_data
]

# ==========================================
# 7. SAVE CSV DATASETS
# ==========================================

datasets = {
    "company_profile.csv": company_data,
    "founders.csv": founders,
    "leadership.csv": leadership,
    "services.csv": services,
    "subsidiaries.csv": subsidiaries,
    "sources.csv": sources
}

print("\n========== SAVING DATASETS ==========")

for filename, records in datasets.items():

    df = pd.DataFrame(records)

    output_file = RAW_DIR / filename

    df.to_csv(
        output_file,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"Successfully saved: {filename}")
    print("Records:", len(df))

# ==========================================
# 8. DATA VALIDATION
# ==========================================

print("\n========== DATA VALIDATION ==========")

for filename in datasets:

    df = pd.read_csv(RAW_DIR / filename)

    print(f"\nDataset: {filename}")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

# ==========================================
# 9. COMPLETION
# ==========================================

print("\n====================================")
print("STAGE 1 RESEARCH DATASETS CREATED!")
print("Company: Infosys Limited")
print("Output folder: data/raw")
print("Total datasets:", len(datasets))
print("====================================")

