
import requests

sources = {
    "Infosys official overview":
        "https://www.infosys.com/about/overview.html",

    "Infosys official annual report":
        "https://www.infosys.com/investors/reports-filings/annual-report/annual/documents/infosys-ar-26.pdf",

    "SEC official company filing":
        "https://www.sec.gov/Archives/edgar/data/1067491/000119312526270520/infy-20260331.htm"
}

headers = {
    "User-Agent": "StageXCompanyResearch/1.0 student research contact: karthikamukesh2005@gmail.com"
}

for name, url in sources.items():
    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=25
        )

        print("\nSOURCE:", name)
        print("STATUS:", response.status_code)
        print("CONTENT TYPE:", response.headers.get("Content-Type"))
        print("CONTENT SIZE:", len(response.content), "bytes")

    except requests.RequestException as error:
        print("\nSOURCE:", name)
        print("ERROR:", error)
