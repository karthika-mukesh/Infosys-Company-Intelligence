
import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Infosys Company Intelligence",
    page_icon="📊",
    layout="wide"
)

# Database location
BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "infosys_company_intelligence.db"

st.title("📊 Infosys Company Intelligence Dashboard")
st.caption("Stage-X Space | Data Analyst Assessment")

if not DB_PATH.exists():
    st.error("Database not found. Complete Stage 4 first.")
    st.stop()

# Load database tables
@st.cache_data
def load_table(table_name):
    with sqlite3.connect(DB_PATH) as connection:
        return pd.read_sql_query(
            f'SELECT * FROM "{table_name}"',
            connection
        )

def available_tables():
    with sqlite3.connect(DB_PATH) as connection:
        result = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type='table'",
            connection
        )
    return result["name"].tolist()

tables = available_tables()

def get_data(table_name):
    if table_name in tables:
        try:
            return load_table(table_name)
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

# Sidebar
st.sidebar.title("Dashboard Navigation")
page = st.sidebar.radio(
    "Select Section",
    [
        "Overview",
        "Company Research",
        "Founders & Leadership",
        "Services",
        "Web Scraping Analysis",
        "Keyword Analysis",
        "Database Information"
    ]
)

# Helper function to display tables
def show_table(data):
    if not data.empty:
        st.dataframe(data, width="stretch")
    else:
        st.info("No records available in this table.")

# Overview
if page == "Overview":

    st.subheader("Company Overview")

    total_founders = len(founders)
    total_leaders = len(leadership)
    total_services = len(services)
    total_subsidiaries = len(subsidiaries)
    total_pages = len(scraped)

    col1, col2, col3 = st.columns(3)

    col1.metric("Founders", total_founders)
    col2.metric("Leadership Records", total_leaders)
    col3.metric("Services", total_services)

    col4, col5, col6 = st.columns(3)

    col4.metric("Subsidiaries", total_subsidiaries)
    col5.metric("Scraped Pages", total_pages)
    col6.metric("Database Tables", len(tables))

    st.divider()

    st.subheader("Project Summary")

    st.write(
        "This dashboard presents Infosys company research, "
        "leadership information, services, website scraping "
        "results and keyword analysis."
    )

    st.subheader("Company Profile")
    show_table(profile)

# Company Research
elif page == "Company Research":

    st.subheader("Company Profile")
    show_table(profile)

    st.subheader("Subsidiaries")
    show_table(subsidiaries)

# Founders and Leadership
elif page == "Founders & Leadership":

    st.subheader("Company Founders")
    show_table(founders)

    st.subheader("Leadership Information")
    show_table(leadership)

# Services
elif page == "Services":

    st.subheader("Infosys Services")
    show_table(services)

    if not services.empty:

        possible_columns = [
            col for col in services.columns
            if col.lower() in [
                "category",
                "service_category",
                "classification"
            ]
        ]

        if possible_columns:
            selected_column = possible_columns[0]

            chart_data = (
                services[selected_column]
                .fillna("Not Available")
                .value_counts()
                .reset_index()
            )

            chart_data.columns = ["Category", "Count"]

            fig = px.bar(
                chart_data,
                x="Category",
                y="Count",
                title="Services by Category"
            )

            st.plotly_chart(fig, width="stretch")

# Web Scraping Analysis
elif page == "Web Scraping Analysis":

    st.subheader("Website Scraping Results")
    show_table(scraped)

    if not scraped.empty and "scraping_status" in scraped.columns:

        status_data = (
            scraped["scraping_status"]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )

        status_data.columns = ["Status", "Count"]

        fig = px.pie(
            status_data,
            names="Status",
            values="Count",
            title="Website Scraping Status"
        )

        st.plotly_chart(fig, width="stretch")

# Keyword Analysis
elif page == "Keyword Analysis":

    st.subheader("Keyword Analysis")
    show_table(keywords)

    if not keywords.empty:
        st.info(
            "The keyword table contains terms extracted "
            "from the collected website content."
        )

# Database Information
elif page == "Database Information":

    st.subheader("Database Tables")

    table_summary = []

    for table_name in tables:
        data = get_data(table_name)

        table_summary.append({
            "Table Name": table_name,
            "Total Records": len(data),
            "Total Columns": len(data.columns)
        })

    summary_df = pd.DataFrame(table_summary)
    show_table(summary_df)

    st.success("Database connection successful!")

st.divider()
st.caption("Stage-X Space | Infosys Company Intelligence Project")
# ==========================================================
# EXECUTIVE INTELLIGENCE
# ==========================================================

st.header("Executive Intelligence")

executive_file = "data/processed/executive_intelligence.csv"

try:
    executive_df = pd.read_csv(executive_file)

    # Summary metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Verified Leaders", len(executive_df))
    col2.metric(
        "Executive Roles",
        len(executive_df[executive_df["role_category"] != "Board Leadership"])
    )
    col3.metric(
        "Board Members",
        len(executive_df[executive_df["role_category"] == "Board Leadership"])
    )

    st.subheader("Leadership Role Distribution")

    role_counts = executive_df["role_category"].value_counts()

    fig = px.pie(
        values=role_counts.values,
        names=role_counts.index,
        title="Executive and Board Role Categories",
        hole=0.4
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Verified Leadership Directory")

    selected_role = st.selectbox(
        "Filter by role category",
        ["All"] + sorted(executive_df["role_category"].unique().tolist())
    )

    if selected_role == "All":
        filtered_df = executive_df
    else:
        filtered_df = executive_df[
            executive_df["role_category"] == selected_role
        ]

    display_columns = [
        "name",
        "designation",
        "role_category",
        "keywords",
        "status"
    ]

    available_columns = [
        col for col in display_columns if col in filtered_df.columns
    ]

    st.dataframe(
        filtered_df[available_columns],
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Executive Profile")

    selected_name = st.selectbox(
        "Select a leader",
        executive_df["name"].tolist()
    )

    selected_person = executive_df[
        executive_df["name"] == selected_name
    ].iloc[0]

    st.markdown(f"### {selected_person['name']}")
    st.write("**Designation:**", selected_person["designation"])
    st.write("**Category:**", selected_person["role_category"])
    st.write("**Keywords:**", selected_person["keywords"])
    st.write("**Processing Method:**", selected_person["processing_method"])

    if "source_url" in executive_df.columns:
        st.write("**Source:**", selected_person["source_url"])

    st.download_button(
        "Download Executive Dataset",
        data=executive_df.to_csv(index=False).encode("utf-8"),
        file_name="infosys_executive_intelligence.csv",
        mime="text/csv"
    )

except FileNotFoundError:
    st.error("Executive intelligence dataset not found.")


# ==========================================
# COMPANY NETWORK
# ==========================================

st.header("Company Network")
st.write("Infosys subsidiaries and associated entities")

import os

subsidiary_path = os.path.join(
    "data", "processed", "cleaned_subsidiaries.csv"
)

if os.path.exists(subsidiary_path):

    network_df = pd.read_csv(subsidiary_path)

    st.metric("Total Subsidiary Records", len(network_df))

    st.subheader("Subsidiary Directory")

    search = st.text_input(
        "Search subsidiaries",
        key="network_search"
    )

    if search:
        network_df = network_df[
            network_df.astype(str).apply(
                lambda row: row.str.contains(
                    search, case=False, na=False
                ).any(),
                axis=1
            )
        ]

    st.dataframe(
        network_df,
        use_container_width=True
    )

    st.download_button(
        "Download Subsidiary Dataset",
        data=network_df.to_csv(index=False),
        file_name="infosys_subsidiaries.csv",
        mime="text/csv"
    )

else:
    st.warning("Subsidiary dataset not found.")
