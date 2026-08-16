from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


DATA_FILE = Path("outputs/dashboard_findings.csv")


st.set_page_config(
    page_title="AWS IaC Risk Dashboard",
    layout="wide",
)

st.title("AWS Infrastructure as Code Risk Dashboard")

st.write(
    "This dashboard presents Checkov findings from deliberately "
    "vulnerable AWS Terraform test files."
)

if not DATA_FILE.exists():
    st.error(
        "The dashboard data file was not found. "
        "Run prepare_dashboard_data.py first."
    )
    st.stop()

data = pd.read_csv(DATA_FILE)

required_columns = [
    "priority",
    "risk_category",
    "file_path",
    "check_id",
    "check_name",
    "risk_score",
]

missing_columns = [
    column for column in required_columns
    if column not in data.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()


st.sidebar.header("Filters")

priority_options = sorted(
    data["priority"].dropna().astype(str).unique()
)

category_options = sorted(
    data["risk_category"].dropna().astype(str).unique()
)

test_case_options = sorted(
    data["test_case"].dropna().astype(str).unique()
)

selected_priorities = st.sidebar.multiselect(
    "Priority",
    priority_options,
)

selected_categories = st.sidebar.multiselect(
    "Risk category",
    category_options,
)

selected_test_cases = st.sidebar.multiselect(
    "Test case",
    test_case_options,
)

filtered_data = data.copy()

if selected_priorities:
    filtered_data = filtered_data[
        filtered_data["priority"].isin(selected_priorities)
    ]

if selected_categories:
    filtered_data = filtered_data[
        filtered_data["risk_category"].isin(selected_categories)
    ]

if selected_test_cases:
    filtered_data = filtered_data[
        filtered_data["test_case"].isin(selected_test_cases)
    ]


total_findings = len(filtered_data)

critical_findings = len(
    filtered_data[filtered_data["priority"] == "Critical"]
)

high_findings = len(
    filtered_data[filtered_data["priority"] == "High"]
)

affected_files = filtered_data["file_path"].nunique()


column1, column2, column3, column4 = st.columns(4)

column1.metric("Total findings", total_findings)
column2.metric("Critical findings", critical_findings)
column3.metric("High findings", high_findings)
column4.metric("Affected files", affected_files)


st.subheader("Findings by priority")

priority_counts = (
    filtered_data["priority"]
    .value_counts()
    .rename_axis("priority")
    .reset_index(name="count")
)

priority_chart = px.bar(
    priority_counts,
    x="priority",
    y="count",
    title="Number of findings by priority",
)

st.plotly_chart(priority_chart, width="stretch")


st.subheader("Findings by risk category")

category_counts = (
    filtered_data["risk_category"]
    .value_counts()
    .rename_axis("risk_category")
    .reset_index(name="count")
)

category_chart = px.bar(
    category_counts,
    x="risk_category",
    y="count",
    title="Number of findings by risk category",
)

st.plotly_chart(category_chart, width="stretch")


st.subheader("Security findings")

display_columns = [
    "test_case",
    "priority",
    "risk_score",
    "risk_category",
    "check_id",
    "check_name",
    "resource",
    "file_path",
    "recommended_action",
    "cis_area",
    "csa_area",
]

available_columns = [
    column for column in display_columns
    if column in filtered_data.columns
]

st.dataframe(
    filtered_data[available_columns],
    width="stretch",
)


st.subheader("Finding details")

if filtered_data.empty:
    st.info("No findings match the selected filters.")
else:
    finding_options = filtered_data.index.tolist()

    selected_index = st.selectbox(
        "Select a finding",
        finding_options,
        format_func=lambda index: (
            f"{filtered_data.loc[index, 'check_id']} | "
            f"{filtered_data.loc[index, 'check_name']}"
        ),
    )

    selected = filtered_data.loc[selected_index]

    st.write("Check ID:", selected.get("check_id", "Unknown"))
    st.write("Check name:", selected.get("check_name", "Unknown"))
    st.write("Test case:", selected.get("test_case", "Unknown"))
    st.write("File:", selected.get("file_path", "Unknown"))
    st.write("Resource:", selected.get("resource", "Unknown"))
    st.write("Risk category:", selected.get("risk_category", "Unknown"))
    st.write("Risk score:", selected.get("risk_score", "Unknown"))
    st.write("Priority:", selected.get("priority", "Unknown"))
    st.write(
        "Recommended action:",
        selected.get("recommended_action", "Not available"),
    )
    st.write("CIS area:", selected.get("cis_area", "Not available"))
    st.write("CSA area:", selected.get("csa_area", "Not available"))
    st.write(
        "Vulnerability intelligence:",
        selected.get(
            "vulnerability_intelligence",
            "Not applicable",
        ),
    )