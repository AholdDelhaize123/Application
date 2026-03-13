import streamlit as st
import pandas as pd
from src.agents.justification_agent import generate_justification

st.set_page_config(page_title="Manager Dashboard")

st.title("Manager Approval Dashboard")

# Load requests
requests = pd.read_csv("data/requests.csv")

pending_requests = requests[requests["status"] == "Pending"]

# Cache AI results in session
if "justifications" not in st.session_state:
    st.session_state.justifications = {}

# Streamlit caching to avoid repeated API calls
@st.cache_data(show_spinner=False)
def cached_justification(reason, employee_name, manager_name):
    return generate_justification(reason, employee_name, manager_name)

# If no pending requests
if len(pending_requests) == 0:
    st.info("No pending requests")
else:

    for index, row in pending_requests.iterrows():

        request_id = row["request_id"]

        st.markdown("---")

        st.subheader(f"Employee: {row['employee_name']}")

        st.write("Reason:", row["reason"])
        manager_name = row["manager_name"]

        # Generate AI only when manager clicks button
        if request_id not in st.session_state.justifications:

            if st.button("Generate AI Justification", key=f"g_{request_id}"):

                with st.spinner("Generating AI justification..."):

                    st.session_state.justifications[request_id] = cached_justification(
                        row["reason"],
                        row["employee_name"],
                        manager_name
                    )

        # Show AI justification if available
        if request_id in st.session_state.justifications:
            st.info(st.session_state.justifications[request_id])

        # Approve / Reject buttons
        col1, col2 = st.columns(2)

        if col1.button("Approve", key=f"a_{request_id}"):

            requests.loc[index, "status"] = "Approved"
            requests.to_csv("data/requests.csv", index=False)

            st.success("Request Approved")
            st.rerun()

        if col2.button("Reject", key=f"r_{request_id}"):

            requests.loc[index, "status"] = "Rejected"
            requests.to_csv("data/requests.csv", index=False)

            st.error("Request Rejected")
            st.rerun()