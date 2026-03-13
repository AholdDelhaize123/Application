import streamlit as st
import pandas as pd

st.title("WFH Analytics Dashboard")

try:
    requests = pd.read_csv("data/requests.csv")
except:
    st.warning("No request data available")
    st.stop()

# ---- Basic Metrics ----

total_requests = len(requests)
approved = len(requests[requests["status"] == "Approved"])
rejected = len(requests[requests["status"] == "Rejected"])
pending = len(requests[requests["status"] == "Pending"])

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Requests", total_requests)
col2.metric("Approved", approved)
col3.metric("Rejected", rejected)
col4.metric("Pending", pending)

st.divider()

# ---- Requests by Employee ----

st.subheader("Requests by Employee")

employee_requests = requests.groupby("employee_name").size().reset_index(name="count")

st.bar_chart(employee_requests.set_index("employee_name"))

# ---- Approval Status Chart ----

st.subheader("Approval Status Distribution")

status_counts = requests["status"].value_counts()

st.bar_chart(status_counts)

# ---- Full Request Table ----

st.subheader("All Requests")

st.dataframe(requests)