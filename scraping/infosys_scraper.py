
import requests
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
from datetime import datetime
import time

# ==========================================
# STAGE 2: INFOSYS WEB SCRAPING
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Official Infosys public webpages
URLS = [
    "https://www.infosys.com/",
    "https://www.infosys.com/about/overview.html",
    "https://www.infosys.com/about/history.html",
    "https://www.infosys.com/about/management-profiles.html",
    "https://www.infosys.com/about/management-profiles/executive-committee.html",
    "https://www.infosys.com/about/subsidiaries.html",
    "https://www.infosys.com/about/alliances.html"
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; CompanyResearchBot/1.0)"
}

records = []

print("\n========== INFOSYS WEB SCRAPER ==========\n")

for url in URLS:

    print("Collecting:", url)

    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=20
        )

        status = response.status_code

        if status == 200:

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            # Page title
            title = (
                soup.title.get_text(strip=True)
                if soup.title else ""
            )

            # Meta description
            meta = soup.find(
                "meta",
                attrs={"name": "description"}
            )

            description = (
                meta.get("content", "")
                if meta else ""
            )

            # Main heading
            heading = soup.find("h1")

            main_heading = (
                heading.get_text(" ", strip=True)
                if heading else ""
            )

            # Page text
            for element in soup([
                "script", "style", "nav",
                "footer", "noscript"
            ]):
                element.decompose()

            page_text = soup.get_text(
                separator=" ",
                strip=True
            )

            # Collect internal links
            links = []

            for link in soup.find_all("a", href=True):

                href = link["href"].strip()

                if href.startswith("/"):
                    href = "https://www.infosys.com" + href

                if "infosys.com" in href:
                    links.append(href)

            records.append({
                "page_url": url,
                "page_title": title,
                "meta_description": description,
                "main_heading": main_heading,
                "page_content": page_text[:15000],
                "internal_links_count": len(set(links)),
                "http_status": status,
                "scraped_at": datetime.now().isoformat(),
                "scraping_status": "Success"
            })

            print("SUCCESS:", title)

        else:

            records.append({
                "page_url": url,
                "http_status": status,
                "scraping_status": "HTTP Error"
            })

            print("HTTP ERROR:", status)

    except requests.exceptions.RequestException as error:

        records.append({
            "page_url": url,
            "http_status": None,
            "scraping_status": "Failed",
            "error_message": str(error)
        })

        print("FAILED:", error)

    time.sleep(1)

# ==========================================
# SAVE SCRAPED DATA
# ==========================================

df = pd.DataFrame(records)

output_file = RAW_DIR / "infosys_scraped_data.csv"

df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

# ==========================================
# SCRAPING SUMMARY
# ==========================================

print("\n========== SCRAPING SUMMARY ==========")

print("Total URLs:", len(URLS))
print("Successful:", (df["scraping_status"] == "Success").sum())
print("Failed:", (df["scraping_status"] == "Failed").sum())

print("\nSaved file:", output_file)

print("\nSTAGE 2 SCRAPING COMPLETED!")