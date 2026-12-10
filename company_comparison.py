
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Competitor Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("📊 IT Company Competitive Intelligence")
st.caption("Compare companies using verified business information.")

# Initial comparison dataset
if "comparison_data" not in st.session_state:
    st.session_state.comparison_data = pd.DataFrame([
        {
            "Company": "Infosys",
            "Founded": 1981,
            "Revenue_USD_Billion": None,
            "Employees": None,
            "Source_URL": ""
        },
        {
            "Company": "TCS",
            "Founded": 1968,
            "Revenue_USD_Billion": None,
            "Employees": None,
            "Source_URL": ""
        },
        {
            "Company": "Wipro",
            "Founded": 1945,
            "Revenue_USD_Billion": None,
            "Employees": None,
            "Source_URL": ""
        }
    ])

st.info(
    "Enter figures from the companies' annual reports. "
    "Revenue should use USD billions and employee count should "
    "use the same reporting period."
)

st.subheader("1. Company data")

edited_data = st.data_editor(
    st.session_state.comparison_data,
    num_rows="dynamic",
    use_container_width=True,
    key="company_editor",
    column_config={
        "Company": st.column_config.TextColumn(
            "Company Name",
            required=True
        ),
        "Founded": st.column_config.NumberColumn(
            "Founded Year",
            min_value=1800,
            max_value=2100,
            step=1
        ),
        "Revenue_USD_Billion": st.column_config.NumberColumn(
            "Revenue (USD Billion)",
            min_value=0.0,
            format="%.2f"
        ),
        "Employees": st.column_config.NumberColumn(
            "Employees",
            min_value=0,
            step=1
        ),
        "Source_URL": st.column_config.LinkColumn(
            "Source / Annual Report URL"
        )
    }
)

st.session_state.comparison_data = edited_data

# Clean data for charts
data = edited_data.copy()

for column in ["Founded", "Revenue_USD_Billion", "Employees"]:
    data[column] = pd.to_numeric(data[column], errors="coerce")

data["Company"] = data["Company"].fillna("").astype(str).str.strip()
data = data[data["Company"] != ""]

st.divider()

st.subheader("2. Select companies to compare")

companies = data["Company"].unique().tolist()

selected = st.multiselect(
    "Choose companies",
    companies,
    default=companies[:3]
)

comparison = data[data["Company"].isin(selected)].copy()

if len(comparison) >= 2:

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Companies Selected",
            len(comparison)
        )

    with col2:
        available_revenue = comparison["Revenue_USD_Billion"].dropna()

        st.metric(
            "Highest Revenue",
            (
                f"{available_revenue.max():,.2f} B USD"
                if not available_revenue.empty
                else "Not entered"
            )
        )

    with col3:
        available_employees = comparison["Employees"].dropna()

        st.metric(
            "Highest Employee Count",
            (
                f"{available_employees.max():,.0f}"
                if not available_employees.empty
                else "Not entered"
            )
        )

    st.divider()

    st.subheader("3. Revenue comparison")

    revenue_data = comparison.dropna(
        subset=["Revenue_USD_Billion"]
    )

    if not revenue_data.empty:
        fig = px.bar(
            revenue_data,
            x="Company",
            y="Revenue_USD_Billion",
            color="Company",
            text_auto=".2f",
            title="Company Revenue (USD Billion)"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Enter verified revenue figures to display this chart.")

    st.subheader("4. Employee comparison")

    employee_data = comparison.dropna(subset=["Employees"])

    if not employee_data.empty:
        fig = px.bar(
            employee_data,
            x="Company",
            y="Employees",
            color="Company",
            text_auto=True,
            title="Employee Count Comparison"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Enter employee counts to display this chart.")

    st.subheader("5. Company age comparison")

    founded_data = comparison.dropna(subset=["Founded"])

    if not founded_data.empty:
        founded_data = founded_data.copy()
        founded_data["Years Since Founded"] = (
            2026 - founded_data["Founded"]
        )

        fig = px.bar(
            founded_data,
            x="Company",
            y="Years Since Founded",
            color="Company",
            text_auto=True,
            title="Years Since Company Founding"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("6. Comparison table")

    st.dataframe(
        comparison,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("Select at least two companies to compare.")

st.divider()

st.subheader("7. Export comparison")

csv = comparison.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download Comparison as CSV",
    data=csv,
    file_name="IT_Company_Comparison.csv",
    mime="text/csv"
)

st.caption(
    "Infosys Company Intelligence Platform | "
    "Competitive Benchmarking Module"
)
