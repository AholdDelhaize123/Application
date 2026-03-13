import streamlit as st
import pandas as pd
import uuid
from datetime import datetime
import os
import re

st.set_page_config(page_title="WFH Request Portal")

st.title("Employee WFH Request Portal")

# Load employee database
employees = pd.read_csv("data/employees.csv")

# Create requests file if it does not exist
if not os.path.exists("data/requests.csv"):
    df = pd.DataFrame(columns=[
        "request_id",
        "employee_id",
        "employee_name",
        "manager_name",
        "reason",
        "status",
        "manager",
        "request_date"
    ])
    df.to_csv("data/requests.csv", index=False)


# -------------------------
# Employee ID Validation
# -------------------------

def validate_employee_id(emp_id):
    pattern = r"^E\d{3}$"   # Example: E101
    return re.match(pattern, emp_id) is not None


# -------------------------
# WFH Reason Validation
# -------------------------

def validate_reason(reason):
    reason = reason.lower()

    WFH_KEYWORDS = [
        "work from home",
        "wfh",
        "remote",
        "working from home",
        "home"
    ]

    return any(word in reason for word in WFH_KEYWORDS)


# -------------------------
# Request Submission
# -------------------------

st.subheader("Submit WFH Request")

employee_id = st.text_input("Employee ID")

reason = st.text_area("Reason for Work From Home")

if st.button("Submit Request"):

    # Validate Employee ID format
    if not validate_employee_id(employee_id):
        st.error("❌ Employee ID must be in format like E101")

    # Check empty reason
    elif reason.strip() == "":
        st.error("Please enter a reason")

    # Validate WFH reason
    elif not validate_reason(reason):
        st.error("❌ Please enter a valid Work From Home related reason")

    else:

        emp = employees[employees["employee_id"] == employee_id]

        if len(emp) == 0:
            st.error("Employee ID not found")

        else:

            employee_name = emp.iloc[0]["name"]
            manager_name = emp.iloc[0]["manager"]

            request_id = str(uuid.uuid4())[:8]

            new_request = {
                "request_id": request_id,
                "employee_id": employee_id,
                "employee_name": employee_name,
                "manager_name": manager_name,
                "reason": reason,
                "status": "Pending",
                "manager": manager_name,
                "request_date": datetime.today().strftime("%Y-%m-%d")
            }

            df = pd.read_csv("data/requests.csv")

            df = pd.concat([df, pd.DataFrame([new_request])], ignore_index=True)

            df.to_csv("data/requests.csv", index=False)

            st.success("✅ Request submitted successfully")


# -------------------------
# Request Tracking
# -------------------------

st.subheader("Track My Requests")

if employee_id:

    df = pd.read_csv("data/requests.csv")

    my_requests = df[df["employee_id"] == employee_id]

    if len(my_requests) > 0:

        st.dataframe(
            my_requests[[
                "request_id",
                "reason",
                "status",
                "request_date"
            ]],
            use_container_width=True
        )

    else:
        st.info("No requests found")