
import requests
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
import re

# Project folders
raw_folder = Path("data/raw")
processed_folder = Path("data/processed")

raw_folder.mkdir(parents=True, exist_ok=True)
processed_folder.mkdir(parents=True, exist_ok=True)

# Official SEC filing URL
url = "https://www.sec.gov/Archives/edgar/data/1067491/000119312526270520/infy-20260331.htm"

# Replace with your own email address
headers = {
    "User-Agent": "StageXCompanyResearch/1.0 karthikamukesh2005@gmail.com"
}

print("Downloading official SEC filing...")

response = requests.get(
    url,
    headers=headers,
    timeout=60
)

response.raise_for_status()

# Save original HTML
html_path = raw_folder / "sec_infosys_20f.html"

with open(html_path, "wb") as file:
    file.write(response.content)

print("Original filing saved:", html_path)

# Extract readable text
soup = BeautifulSoup(response.content, "html.parser")

for element in soup(["script", "style", "noscript"]):
    element.decompose()

text = soup.get_text(separator="\n")

# Clean unnecessary blank lines
lines = [
    re.sub(r"\s+", " ", line).strip()
    for line in text.splitlines()
]

lines = [line for line in lines if line]
clean_text = "\n".join(lines)

# Save extracted text
text_path = processed_folder / "sec_infosys_20f_text.txt"
text_path.write_text(clean_text, encoding="utf-8")

print("Extracted text saved:", text_path)
print("Total text characters:", len(clean_text))

# Search for leadership-related terms
keywords = [
    "Chief Executive Officer",
    "Chief Financial Officer",
    "Chief Technology Officer",
    "Chief Operating Officer",
    "Chief Human Resources Officer",
    "Board of Directors",
    "Executive Officers"
]

print("\n========== LEADERSHIP SEARCH RESULTS ==========")

for keyword in keywords:
    matches = [
        i for i, line in enumerate(lines)
        if keyword.lower() in line.lower()
    ]

    print(f"\n{keyword}: {len(matches)} matches")

    for index in matches[:2]:
        start = max(0, index - 2)
        end = min(len(lines), index + 4)

        for result in lines[start:end]:
            print(" ", result[:250])

# Save source information
source_info = pd.DataFrame([{
    "source_name": "SEC official Infosys filing",
    "source_url": url,
    "http_status": response.status_code,
    "content_type": response.headers.get("Content-Type"),
    "downloaded_bytes": len(response.content),
    "extracted_characters": len(clean_text)
}])

source_info.to_csv(
    raw_folder / "sec_source_metadata.csv",
    index=False
)

print("\n========== EXTRACTION COMPLETED ==========")
print("Check data/raw and data/processed folders.")
