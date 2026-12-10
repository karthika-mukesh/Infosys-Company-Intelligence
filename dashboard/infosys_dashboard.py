
import sqlite3
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

# =========================================================
# 1. CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Infosys | Company Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "infosys_company_intelligence.db"

EXECUTIVE_PATHS = [
    BASE_DIR / "data" / "processed" / "executive_intelligence.csv",
    BASE_DIR / "ai_processing" / "data" / "processed" / "executive_intelligence.csv",
]

# =========================================================
# 2. PROFESSIONAL DASHBOARD DESIGN
# =========================================================

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.block-container {
    padding-top: 1.5rem;
}
[data-testid="stMetric"] {
    background: white;
    padding: 17px;
    border-radius: 12px;
    border: 1px solid #e5e9f0;
    box-shadow: 0 2px 5px rgba(0,0,0,0.04);
}
div[data-testid="stMetricValue"] {
    color: #1769aa;
}
.stTabs [data-baseweb="tab"] {
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

st.title("📊 Infosys Company Intelligence Platform")
st.caption("Advanced Business Intelligence | Stage-X Space Data Analyst Assessment")

# =========================================================
# 3. DATABASE CONNECTION
# =========================================================

if not DB_PATH.exists():
    st.error(f"Database not found: {DB_PATH}")
    st.stop()


@st.cache_data(ttl=60)
def available_tables():
    with sqlite3.connect(DB_PATH) as conn:
        result = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type='table'",
            conn
        )
    return result["name"].tolist()


@st.cache_data(ttl=60)
def load_table(table_name):
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(
            f'SELECT * FROM "{table_name}"',
            conn
        )


tables = available_tables()


def get_data(name):
    if name in tables:
        try:
            return load_table(name)
        except Exception:
            return pd.DataFrame()
    return pd.DataFrame()


profile = get_data("company_profile")
founders = get_data("founders")
leadership = get_data("leadership")
services = get_data("services")
subsidiaries = get_data("subsidiaries")
scraped = get_data("scraped_data")
keywords = get_data("keyword_analysis")


def find_executive_file():
    for path in EXECUTIVE_PATHS:
        if path.exists():
            return path
    return None


EXECUTIVE_FILE = find_executive_file()

if EXECUTIVE_FILE:
    try:
        executives = pd.read_csv(EXECUTIVE_FILE)
    except Exception:
        executives = pd.DataFrame()
else:
    executives = pd.DataFrame()


# =========================================================
# 4. HELPER FUNCTIONS
# =========================================================

def show_table(df):
    if df.empty:
        st.info("No records available.")
    else:
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )


def metric_row(items):
    cols = st.columns(len(items))
    for col, (label, value) in zip(cols, items):
        col.metric(label, value)


def find_column(df, possible_names):
    for name in possible_names:
        for col in df.columns:
            if col.lower().strip() == name.lower():
                return col
    return None


def make_download(df, filename, label="Download CSV"):
    if not df.empty:
        st.download_button(
            label,
            df.to_csv(index=False).encode("utf-8"),
            file_name=filename,
            mime="text/csv"
        )


def search_filter(df, columns):
    if df.empty:
        return df

    search = st.text_input(
        "🔍 Search records",
        key="search_" + str(id(df))
    )

    filtered = df.copy()

    if search:
        mask = filtered.astype(str).apply(
            lambda col: col.str.contains(
                search,
                case=False,
                na=False
            )
        ).any(axis=1)

        filtered = filtered[mask]

    return filtered


def chart_empty(message="Not enough data to generate this chart."):
    st.info(message)


# =========================================================
# 5. SIDEBAR NAVIGATION
# =========================================================

st.sidebar.title("🏢 Infosys Intelligence")
st.sidebar.caption("Interactive Analytics Portal")

pages = [
    "Executive Overview",
    "Company Research",
    "Founders & Leadership",
    "Executive Intelligence",
    "LinkedIn Intelligence",
    "Ask Infosys Assistant",
    "Competitor Analysis",
    "Data Quality Monitor",
    "Services Analytics",
    "Web Scraping Analysis",
    "Keyword Intelligence",
    "Database Explorer"
]


page = st.sidebar.radio(
    "NAVIGATION",
    pages
)

st.sidebar.divider()

st.sidebar.markdown("### Data Status")
st.sidebar.success("SQLite Connected")

st.sidebar.write(f"Database tables: {len(tables)}")
st.sidebar.write(f"Executive records: {len(executives)}")

st.sidebar.divider()
st.sidebar.caption("Stage-X Space | Infosys Assessment")


# =========================================================
# 6. EXECUTIVE OVERVIEW
# =========================================================

if page == "Executive Overview":

    st.header("Executive Overview")
    st.write(
        "A consolidated view of company research, "
        "leadership, services and web intelligence."
    )

    metric_row([
        ("Founders", len(founders)),
        ("Leadership Records", len(leadership)),
        ("Verified Executives", len(executives)),
        ("Services", len(services)),
    ])

    st.write("")

    metric_row([
        ("Subsidiaries", len(subsidiaries)),
        ("Scraped Pages", len(scraped)),
        ("Keywords", len(keywords)),
        ("Database Tables", len(tables)),
    ])

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Executive Role Distribution")

        role_col = find_column(
            executives,
            ["role_category", "category", "department"]
        )

        if role_col:
            counts = (
                executives[role_col]
                .fillna("Unknown")
                .value_counts()
                .reset_index()
            )
            counts.columns = ["Role", "Count"]

            fig = px.pie(
                counts,
                names="Role",
                values="Count",
                hole=0.48,
                title="Leadership Distribution"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            chart_empty("Executive role category is unavailable.")

    with right:
        st.subheader("Services Overview")

        category_col = find_column(
            services,
            ["category", "service_category", "classification"]
        )

        if category_col:
            counts = services[category_col].fillna(
                "Unknown"
            ).value_counts().reset_index()

            counts.columns = ["Category", "Count"]

            fig = px.bar(
                counts,
                x="Category",
                y="Count",
                color="Category",
                title="Services by Category"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            chart_empty("Service category is unavailable.")

    st.divider()

    st.subheader("Company Profile")
    show_table(profile)

    st.subheader("Recent Executive Records")
    show_table(executives.head(10))


# =========================================================
# 7. COMPANY RESEARCH
# =========================================================

elif page == "Company Research":

    st.header("🏢 Company Research")

    tab1, tab2, tab3 = st.tabs([
        "Company Profile",
        "Founders",
        "Subsidiaries"
    ])

    with tab1:
        st.subheader("Infosys Company Information")
        show_table(profile)
        make_download(profile, "infosys_company_profile.csv")

    with tab2:
        st.subheader("Company Founders")
        show_table(founders)
        make_download(founders, "infosys_founders.csv")

    with tab3:
        st.subheader("Subsidiary Information")
        show_table(subsidiaries)
        make_download(subsidiaries, "infosys_subsidiaries.csv")


# =========================================================
# 8. FOUNDERS AND LEADERSHIP
# =========================================================

elif page == "Founders & Leadership":

    st.header("👥 Founders & Leadership")

    tab1, tab2 = st.tabs([
        "Founders",
        "Leadership Directory"
    ])

    with tab1:
        st.subheader("Company Founders")
        show_table(founders)

    with tab2:
        st.subheader("Searchable Leadership Directory")

        filtered = search_filter(
            leadership,
            leadership.columns.tolist()
        )

        show_table(filtered)

        make_download(
            filtered,
            "infosys_leadership_filtered.csv"
        )


# =========================================================
# 9. EXECUTIVE INTELLIGENCE
# =========================================================

elif page == "Executive Intelligence":

    st.header("🧠 Executive Intelligence")

    if executives.empty:
        st.warning(
            "Executive intelligence dataset is unavailable. "
            "Check the executive_intelligence.csv location."
        )
        st.stop()

    role_col = find_column(
        executives,
        ["role_category", "category"]
    )

    name_col = find_column(
        executives,
        ["name", "executive_name"]
    )

    designation_col = find_column(
        executives,
        ["designation", "position", "title"]
    )

    status_col = find_column(
        executives,
        ["status", "verification_status"]
    )

    metric_row([
        ("Total Records", len(executives)),
        (
            "Role Categories",
            executives[role_col].nunique()
            if role_col else 0
        ),
        (
            "Verified Records",
            (
                executives[status_col].astype(str)
                .str.contains("verified", case=False, na=False)
                .sum()
                if status_col else "N/A"
            )
        )
    ])

    st.divider()

    if role_col:
        st.subheader("Leadership Distribution")

        role_data = (
            executives[role_col]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )

        role_data.columns = ["Role", "Count"]

        fig = px.bar(
            role_data,
            x="Role",
            y="Count",
            color="Role",
            title="Executive Distribution by Role",
            text="Count"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Executive Directory")

    filtered = executives.copy()

    if role_col:
        selected_roles = st.multiselect(
            "Filter by role",
            sorted(
                executives[role_col]
                .dropna()
                .astype(str)
                .unique()
            )
        )

        if selected_roles:
            filtered = filtered[
                filtered[role_col].astype(str).isin(selected_roles)
            ]

    filtered = search_filter(
        filtered,
        filtered.columns.tolist()
    )

    show_table(filtered)

    make_download(
        filtered,
        "infosys_filtered_executives.csv"
    )

    st.divider()

    st.subheader("Individual Executive Profile")

    if name_col:
        names = executives[name_col].dropna().astype(str).tolist()

        if names:
            selected_name = st.selectbox(
                "Select an executive",
                names
            )

            person = executives[
                executives[name_col].astype(str) == selected_name
            ].iloc[0]

            st.markdown(f"### {selected_name}")

            for col in executives.columns:
                st.write(f"**{col.replace('_', ' ').title()}:** {person[col]}")

            linkedin_col = find_column(
                executives,
                ["linkedin_url", "linkedin", "linkedin_profile"]
            )

            if linkedin_col:
                link = person[linkedin_col]

                if pd.notna(link) and str(link).startswith("https://"):
                    st.link_button(
                        "Open LinkedIn Profile",
                        str(link)
                    )

            source_col = find_column(
                executives,
                ["source_url", "source", "reference_url"]
            )

            if source_col:
                source = person[source_col]

                if pd.notna(source) and str(source).startswith("http"):
                    st.link_button(
                        "Open Verification Source",
                        str(source)
                    )


# =========================================================
# 10. LINKEDIN INTELLIGENCE
# =========================================================


elif page == "LinkedIn Intelligence":

    st.header("🔗 Infosys LinkedIn Intelligence")

    st.link_button(
        "Visit Official Infosys LinkedIn",
        "https://www.linkedin.com/company/infosys/"
    )

    st.divider()

    st.subheader("Executive Professional Directory")

    if not executives.empty:

        for _, person in executives.iterrows():

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:
                    st.subheader(person["name"])
                    st.write(person["designation"])
                    st.caption(person["role_category"])

                    if "verification_status" in executives.columns:
                        st.caption(person["verification_status"])

                with col2:
                    url = person.get("linkedin_url")

                    if pd.notna(url) and str(url).startswith("https://"):
                        st.link_button("View Profile", str(url))
                    else:
                        search_url = person.get("linkedin_search_url")

                        if pd.notna(search_url):
                            st.link_button("Search LinkedIn", str(search_url))

                    source = person.get("source")

                    if pd.notna(source) and str(source).startswith("https://"):
                        st.link_button("SEC Source", str(source))

    st.metric("Executive Records", len(executives))

    st.caption(
        "Individual profile links are search references unless "
        "a direct profile URL has been independently verified."
    )

# =========================================================
# 11. SERVICES ANALYTICS
# =========================================================

elif page == "Services Analytics":

    st.header("📈 Services Analytics")

    if services.empty:
        st.info("Service data is unavailable.")
        st.stop()

    st.metric("Total Service Records", len(services))

    category_col = find_column(
        services,
        ["category", "service_category", "classification"]
    )

    if category_col:

        chart_data = (
            services[category_col]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )

        chart_data.columns = ["Category", "Count"]

        fig = px.bar(
            chart_data,
            x="Category",
            y="Count",
            color="Category",
            text="Count",
            title="Service Category Analysis"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Service Search")

    filtered = search_filter(
        services,
        services.columns.tolist()
    )

    show_table(filtered)

    make_download(
        filtered,
        "infosys_services.csv"
    )


# =========================================================
# 12. WEB SCRAPING ANALYSIS
# =========================================================

elif page == "Web Scraping Analysis":

    st.header("🌐 Web Scraping Intelligence")

    st.metric("Total Scraped Records", len(scraped))

    if scraped.empty:
        st.info("No scraped records available.")
        st.stop()

    status_col = find_column(
        scraped,
        ["scraping_status", "status"]
    )

    if status_col:

        status_data = (
            scraped[status_col]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )

        status_data.columns = ["Status", "Count"]

        col1, col2 = st.columns(2)

        with col1:
            fig = px.pie(
                status_data,
                names="Status",
                values="Count",
                hole=0.4,
                title="Scraping Status Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig = px.bar(
                status_data,
                x="Status",
                y="Count",
                color="Status",
                title="Scraping Results"
            )

            st.plotly_chart(fig, use_container_width=True)

    st.subheader("Scraped Data Explorer")

    filtered = search_filter(
        scraped,
        scraped.columns.tolist()
    )

    show_table(filtered)

    make_download(
        filtered,
        "infosys_scraped_data.csv"
    )


# =========================================================
# 13. KEYWORD INTELLIGENCE
# =========================================================

elif page == "Keyword Intelligence":

    st.header("🔍 Keyword Intelligence")

    if keywords.empty:
        st.info("Keyword analysis data is unavailable.")
        st.stop()

    st.metric("Keyword Records", len(keywords))

    keyword_col = find_column(
        keywords,
        ["keyword", "term", "word"]
    )

    count_col = find_column(
        keywords,
        ["count", "frequency", "occurrences"]
    )

    if keyword_col and count_col:

        chart_data = keywords.copy()

        chart_data[count_col] = pd.to_numeric(
            chart_data[count_col],
            errors="coerce"
        )

        chart_data = chart_data.dropna(
            subset=[count_col]
        ).nlargest(15, count_col)

        fig = px.bar(
            chart_data,
            x=count_col,
            y=keyword_col,
            orientation="h",
            color=count_col,
            title="Top 15 Keywords"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Keyword Search")

    filtered = search_filter(
        keywords,
        keywords.columns.tolist()
    )

    show_table(filtered)

    make_download(
        filtered,
        "infosys_keyword_analysis.csv"
    )


# =========================================================
# 14. DATABASE EXPLORER
# =========================================================

elif page == "Database Explorer":

    st.header("🗄️ Database Explorer")

    st.success("SQLite database connection successful.")

    summary = []

    for table_name in tables:

        data = get_data(table_name)

        summary.append({
            "Table Name": table_name,
            "Total Records": len(data),
            "Total Columns": len(data.columns),
            "Missing Values": int(data.isna().sum().sum())
        })

    summary_df = pd.DataFrame(summary)

    st.subheader("Database Table Summary")

    show_table(summary_df)

    st.divider()

    st.subheader("Explore Individual Tables")

    selected_table = st.selectbox(
        "Choose a database table",
        tables
    )

    selected_data = get_data(selected_table)

    st.write(f"Table: {selected_table}")
    st.write(f"Rows: {len(selected_data)}")
    st.write(f"Columns: {len(selected_data.columns)}")

    show_table(selected_data)

    st.subheader("Data Quality Report")

    quality = pd.DataFrame({
        "Column": selected_data.columns,
        "Missing Values": selected_data.isna().sum().values,
        "Missing Percentage": (
            selected_data.isna().mean().values * 100
        ).round(2)
    })

    show_table(quality)

    make_download(
        selected_data,
        f"{selected_table}.csv"
    )


# =========================================================
# 15. ASK INFOSYS ASSISTANT
# =========================================================

elif page == "Ask Infosys Assistant":

    st.header("Ask Infosys Assistant")

    question = st.text_input(
        "Ask a question about Infosys"
    )

    if st.button("Search"):

        if question.strip():

            results = []

            for table_name in tables:

                data = get_data(table_name)

                if not data.empty:

                    mask = data.astype(str).apply(
                        lambda col: col.str.contains(
                            question,
                            case=False,
                            na=False
                        )
                    ).any(axis=1)

                    matched = data[mask].head(10).copy()

                    if not matched.empty:
                        matched["Source Table"] = table_name
                        results.append(matched)

            if results:
                st.success("Matching records found!")
                show_table(pd.concat(results, ignore_index=True))
            else:
                st.warning("No matching records found.")

        else:
            st.warning("Please enter a question.")

# =========================================================
# 16. COMPETITOR ANALYSIS
# =========================================================

elif page == "Competitor Analysis":

    st.header("Competitor Analysis")

    st.write("Compare Infosys with other IT companies.")

    comparison = pd.DataFrame({
        "Company": ["Infosys", "TCS", "Wipro"],
        "Founded Year": [1981, 1968, 1945],
        "Revenue (USD Billion)": [None, None, None],
        "Employees": [None, None, None]
    })

    st.subheader("Company Comparison")

    edited_data = st.data_editor(
        comparison,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Comparison Table")
    show_table(edited_data)

    st.info(
        "Enter verified revenue and employee figures "
        "to compare the companies accurately."
    )

    make_download(
        edited_data,
        "competitor_analysis.csv"
    )

# =========================================================
# 17. DATA QUALITY MONITOR
# =========================================================

elif page == "Data Quality Monitor":

    st.header("Data Quality Monitor")

    st.write("Check the quality of data stored in the Infosys database.")

    quality_summary = []

    for table_name in tables:

        data = get_data(table_name)

        total_cells = data.size
        missing_values = int(data.isna().sum().sum())
        duplicate_rows = int(data.duplicated().sum())

        completeness = (
            ((total_cells - missing_values) / total_cells) * 100
            if total_cells > 0 else 0
        )

        quality_summary.append({
            "Table": table_name,
            "Total Rows": len(data),
            "Missing Values": missing_values,
            "Duplicate Rows": duplicate_rows,
            "Completeness (%)": round(completeness, 2)
        })

    quality_df = pd.DataFrame(quality_summary)

    st.subheader("Database Quality Summary")
    show_table(quality_df)

    st.subheader("Overall Data Quality")

    if not quality_df.empty:
        average_quality = quality_df["Completeness (%)"].mean()

        st.metric(
            "Average Data Completeness",
            f"{average_quality:.2f}%"
        )

    make_download(
        quality_df,
        "infosys_data_quality_report.csv"
    )


# =========================================================
# 15. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;color:gray;">
        <b>Infosys Company Intelligence Platform</b><br>
        Stage-X Space | Data Analyst Assessment<br>
        Python | Pandas | SQLite | Streamlit | Plotly
    </div>
    """,
    unsafe_allow_html=True
)
