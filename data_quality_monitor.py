
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from pathlib import Path

# -----------------------------------------
# 1. CONFIGURATION
# -----------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "infosys_company_intelligence.db"

st.set_page_config(
    page_title="Data Quality Monitor",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Data Quality & Source Verification Monitor")
st.caption(
    "Monitor missing values, duplicates, data completeness "
    "and source URL quality."
)

# -----------------------------------------
# 2. DATABASE CONNECTION
# -----------------------------------------

@st.cache_data(ttl=60)
def get_tables():
    if not DB_PATH.exists():
        return []

    with sqlite3.connect(DB_PATH) as conn:
        result = pd.read_sql_query(
            """
            SELECT name
            FROM sqlite_master
            WHERE type='table'
            AND name NOT LIKE 'sqlite_%'
            """,
            conn
        )

    return result["name"].tolist()


@st.cache_data(ttl=60)
def load_table(table_name):
    if table_name not in get_tables():
        return pd.DataFrame()

    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(
            f'SELECT * FROM "{table_name}"',
            conn
        )


tables = get_tables()

if not tables:
    st.error("Database not found or no tables available.")
    st.stop()

# -----------------------------------------
# 3. SELECT TABLE
# -----------------------------------------

st.subheader("1. Select database table")

selected_table = st.selectbox(
    "Choose a table to inspect",
    tables
)

df = load_table(selected_table)

if df.empty:
    st.warning("This table contains no records.")
    st.stop()

# -----------------------------------------
# 4. DATA QUALITY CALCULATIONS
# -----------------------------------------

total_rows = len(df)
total_columns = len(df.columns)
total_cells = total_rows * total_columns

missing_by_column = df.isna().sum()

missing_cells = int(missing_by_column.sum())

duplicate_rows = int(df.duplicated().sum())

complete_cells = total_cells - missing_cells

completeness = (
    (complete_cells / total_cells) * 100
    if total_cells else 0
)

missing_percentage = (
    (missing_cells / total_cells) * 100
    if total_cells else 0
)

# -----------------------------------------
# 5. KPI CARDS
# -----------------------------------------

st.subheader("2. Data quality overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Records", f"{total_rows:,}")
c2.metric("Total Columns", total_columns)
c3.metric("Missing Values", f"{missing_cells:,}")
c4.metric("Duplicate Rows", f"{duplicate_rows:,}")

c5, c6 = st.columns(2)

c5.metric("Data Completeness", f"{completeness:.2f}%")
c6.metric("Missing Data", f"{missing_percentage:.2f}%")

# -----------------------------------------
# 6. DATA COMPLETENESS STATUS
# -----------------------------------------

st.subheader("3. Data completeness status")

if completeness >= 95:
    st.success("Excellent data completeness")
elif completeness >= 80:
    st.warning("Moderate data completeness - review missing values")
else:
    st.error("Low data completeness - cleaning is recommended")

st.progress(int(round(completeness)))

# -----------------------------------------
# 7. MISSING VALUE ANALYSIS
# -----------------------------------------

st.subheader("4. Missing value analysis")

missing_report = pd.DataFrame({
    "Column": df.columns,
    "Missing Count": missing_by_column.values,
    "Missing Percentage": (
        missing_by_column.values / total_rows * 100
        if total_rows else 0
    )
})

missing_report = missing_report.sort_values(
    "Missing Count",
    ascending=False
)

st.dataframe(
    missing_report,
    use_container_width=True,
    hide_index=True
)

missing_chart = missing_report[
    missing_report["Missing Count"] > 0
]

if not missing_chart.empty:
    fig = px.bar(
        missing_chart,
        x="Column",
        y="Missing Count",
        color="Missing Count",
        title="Missing Values by Column"
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.success("No missing values detected in this table.")

# -----------------------------------------
# 8. DUPLICATE RECORD ANALYSIS
# -----------------------------------------

st.subheader("5. Duplicate record analysis")

st.write(f"Detected duplicate rows: **{duplicate_rows}**")

if duplicate_rows > 0:
    duplicate_data = df[df.duplicated(keep=False)]

    st.dataframe(
        duplicate_data,
        use_container_width=True,
        hide_index=True
    )
else:
    st.success("No completely duplicated rows detected.")

# -----------------------------------------
# 9. SOURCE URL VALIDATION
# -----------------------------------------

st.subheader("6. Source URL validation")

url_columns = [
    col for col in df.columns
    if any(word in col.lower() for word in ["url", "source", "link"])
]

if url_columns:

    selected_url_column = st.selectbox(
        "Select source URL column",
        url_columns
    )

    values = df[selected_url_column].fillna("").astype(str).str.strip()

    empty_urls = values.eq("") | values.str.lower().isin(
        ["nan", "none", "null"]
    )

    valid_format = values.str.match(
        r"^https?://\S+$",
        case=False
    )

    invalid_urls = (~empty_urls) & (~valid_format)

    url_report = pd.DataFrame({
        "URL": values,
        "Status": [
            "Missing" if empty else
            "Valid format" if valid else
            "Invalid format"
            for empty, valid in zip(empty_urls, valid_format)
        ]
    })

    u1, u2, u3 = st.columns(3)

    u1.metric("Missing URLs", int(empty_urls.sum()))
    u2.metric("Valid URL Formats", int(valid_format.sum()))
    u3.metric("Invalid URL Formats", int(invalid_urls.sum()))

    st.dataframe(
        url_report,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "URL validation checks format only. It does not confirm "
        "that a website is reachable or that the source content is authentic."
    )

else:
    st.info("No URL or source column was detected in this table.")

# -----------------------------------------
# 10. DATA PREVIEW
# -----------------------------------------

st.subheader("7. Database record preview")

st.dataframe(
    df.head(100),
    use_container_width=True,
    hide_index=True
)

# -----------------------------------------
# 11. EXPORT REPORTS
# -----------------------------------------

st.subheader("8. Download quality reports")

col1, col2, col3 = st.columns(3)

summary = pd.DataFrame([{
    "Table": selected_table,
    "Total Rows": total_rows,
    "Total Columns": total_columns,
    "Missing Values": missing_cells,
    "Duplicate Rows": duplicate_rows,
    "Completeness Percentage": round(completeness, 2)
}])

with col1:
    st.download_button(
        "Download Summary CSV",
        summary.to_csv(index=False).encode("utf-8"),
        "data_quality_summary.csv",
        "text/csv"
    )

with col2:
    st.download_button(
        "Download Missing Values CSV",
        missing_report.to_csv(index=False).encode("utf-8"),
        "missing_values_report.csv",
        "text/csv"
    )

with col3:
    st.download_button(
        "Download Full Table CSV",
        df.to_csv(index=False).encode("utf-8"),
        f"{selected_table}_data.csv",
        "text/csv"
    )

st.divider()

st.caption(
    "Infosys Company Intelligence Platform | "
    "Data Quality & Validation Module | Python + Pandas + SQLite"
)
