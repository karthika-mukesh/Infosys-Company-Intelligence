# Infosys Company Intelligence Platform – Stage-X 2026

## 1. Project Overview

The Infosys Company Intelligence Platform is a data analytics and research project developed as part of the Stage-X Data Analyst assessment.

The project collects, processes, validates, stores and visualises publicly available information about Infosys Limited.

It combines Python automation, data processing, executive intelligence, SQLite database management, interactive dashboards and a responsive website.

## 2. Project Objectives

- Research Infosys company information.
- Collect information from publicly accessible sources.
- Extract and structure company and leadership information.
- Clean and validate datasets.
- Categorise executive and board leadership records.
- Store structured information in an SQLite database.
- Build interactive visualisations and a dashboard.
- Present findings through a professional website.

## 3. Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python 3.11 |
| Data Processing | Pandas |
| Web Scraping | Requests, BeautifulSoup, lxml |
| Data Storage | SQLite |
| Dashboard | Streamlit |
| Visualisation | Plotly |
| Website | HTML, CSS, JavaScript |
| Development | Visual Studio Code |
| Research Assistance | ChatGPT |

## 4. Project Workflow

### Stage 1 – Company Research
Collected and organised company profile, founders, leadership, services, subsidiaries and source information.

### Stage 2 – Web Scraping and Automation
Developed Python automation to access selected public Infosys webpages.

The Infosys website returned HTTP 403 responses during the scraping attempts. These responses were recorded rather than treated as successfully scraped content.

An accessible SEC filing was used as an alternative primary source.

### Stage 3 – AI-Assisted Data Processing and Executive Intelligence
Downloaded and extracted text from the FY2026 SEC Form 20-F filing.

Performed data cleaning, validation, keyword analysis and rule-based NLP classification.

Created a verified leadership dataset containing five records:

- Salil Parekh – Chief Executive Officer and Managing Director
- Jayesh Sanghrajka – Chief Financial Officer
- Inderpreet Sawhney – Chief Legal Officer and Chief Compliance Officer
- Shaji Mathew – Chief Human Resources Officer
- Nandan M. Nilekani – Non-executive, Non-Independent Chairman

Executive records were checked against the SEC filing.

**Processing transparency:** Role classification and executive summaries in the automated pipeline use Python rules and templates. ChatGPT was used as a research and development assistant. No external generative AI API or trained machine-learning model is claimed as part of the automated pipeline.

### Stage 4 – Database Development
Created an SQLite database to organise company research and processed information.

Database file:

`database/infosys_company_intelligence.db`

The database includes company profile, founders, leadership, services, subsidiaries, scraped-data records, keyword analysis, data quality and verified executive information.

### Stage 5 – Interactive Dashboard
Developed a Streamlit dashboard with:

- Company overview
- Company research
- Founders and leadership
- Services
- Web scraping analysis
- Keyword analysis
- Database information
- Executive intelligence
- Leadership role distribution
- Executive profile filtering

Plotly is used for interactive visualisations.

### Stage 6 – Website Development
Created a responsive company intelligence website using HTML and CSS.

The website presents company information, verified leadership, project methodology, technology stack and a link to the interactive dashboard.

## 5. Data Sources

Primary filing:

https://www.sec.gov/Archives/edgar/data/1067491/000119312526270520/infy-20260331.htm

Additional company research sources:

- https://www.infosys.com/about/overview.html
- https://www.infosys.com/about/history.html
- https://www.infosys.com/about/management-profiles.html
- https://www.infosys.com/about/subsidiaries.html
- https://www.infosys.com/investors.html

The Infosys website returned HTTP 403 during automated access attempts. The SEC filing was successfully downloaded and processed.

## 6. Project Structure

```text
StageX_Company_Intelligence/
│
├── ai_processing/
│   ├── extract_sec_infosys.py
│   ├── infosys_ai_processing.py
│   ├── build_verified_executives.py
│   ├── build_executive_intelligence.py
│   └── inspect_executive_context.py
│
├── scraping/
│   └── infosys_scraper.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│   ├── infosys_company_intelligence.db
│   ├── create_infosys_database.py
│   ├── update_verified_executives.py
│   └── verify_database.py
│
├── dashboard/
│   └── infosys_dashboard.py
│
├── website/
│   └── index.html
│
├── reports/
│   └── company_intelligence_report.txt
│
├── research/
├── stage1_company_research.py
├── requirements.txt
└── README.md
```

## 7. Installation and Execution

### Requirements

- Python 3.11 or later
- Visual Studio Code

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the Streamlit dashboard

From the project root:

```bash
python -m streamlit run dashboard/infosys_dashboard.py
```

Open:

`http://localhost:8501`

### Open the website

Open `website/index.html` in a web browser.

The dashboard link on the website points to the local Streamlit server. A deployed dashboard URL must be configured separately for public access.

## 8. Database Verification

Run:

```bash
python database/verify_database.py
```

This checks the verified executive records and SQLite database integrity.

## 9. Challenges and Solutions

| Challenge | Solution |
|---|---|
| Infosys webpages returned HTTP 403 | Recorded access failures and used an accessible SEC filing |
| Unstructured filing content | Extracted and processed filing text using Python |
| Inconsistent leadership records | Checked designations against the filing |
| Database column mismatch | Inspected SQLite table schema and corrected validation queries |
| Data quality issues | Added cleaning and validation steps |
| Dashboard integration | Connected processed datasets to Streamlit |

## 10. Project Outcomes

- Developed a structured company research dataset.
- Successfully extracted and processed an SEC filing.
- Created five verified executive and board leadership records.
- Built an SQLite company intelligence database.
- Developed an interactive Streamlit dashboard.
- Created a responsive website for presenting the project.

## 11. Limitations and Future Improvements

- Resolve access restrictions for additional official webpages.
- Expand company network and subsidiary relationship analysis.
- Integrate an authorised generative AI API for automated summaries.
- Add more interactive filters and executive relationship visualisations.
- Deploy the website and dashboard to public hosting platforms.
- Automate scheduled data updates.

## 12. Author and Project Information

**Project:** Infosys Company Intelligence Platform  
**Assessment:** Stage-X Data Analyst Assessment  
**Year:** 2026  
**Tools:** Python, Pandas, SQLite, Streamlit, Plotly, HTML and CSS

---

This project demonstrates practical skills in data research, Python automation, data cleaning, structured storage, analytical visualisation and dashboard development.
## Live Project Links

- Website: https://karthika-mukesh.github.io/Infosys-Company-Intelligence/
- Interactive Dashboard: https://infosys-intelligence-karthika1.streamlit.app/
- GitHub Repository: https://github.com/karthika-mukesh/Infosys-Company-Intelligence