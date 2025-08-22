import streamlit as st
import pandas as pd
import os
import re  # for email validation

st.title("City of Davis Issue Reporter")

# --- Email regex pattern (accessible globally) ---
email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

# Path to store the reports
file_path = "davis_issue_reports.csv"

# --- Escalation threshold ---
ESCALATION_THRESHOLD = 5  # Number of upvotes needed to "escalate" an issue

# --- Initialize session state ---
if "vote_trigger" not in st.session_state:
    st.session_state.vote_trigger = 0  # counter to trigger rerender

# --- Password-protected Clear All Reports ---
clear_password = "admin123"  # change this to your preferred password
with st.expander("Admin: Clear All Reports"):
    entered_password = st.text_input("Enter password to clear all reports", type="password", key="clear_pass")
    if st.button("🗑️ Clear All Reports"):
        if entered_password == clear_password:
            if os.path.exists(file_path):
                os.remove(file_path)
            st.session_state.clear()  # reset session state
            st.success("✅ All reports and session state cleared!")
        else:
            st.error("❌ Incorrect password. You cannot clear the reports.")

# --- Form for submitting new reports ---
with st.form("report_form"):
    name = st.text_input("Your Name")
    email = st.text_input("Your Email")
    issue_type = st.selectbox(
        "Select Issue Type",
        ["Pothole", "Streetlight Out", "Graffiti", "Noise Complaint", "Other"]
    )
    location = st.text_input("Location (street, intersection, or landmark)")
    description = st.text_area("Describe the issue")
    submitted = st.form_submit_button("Submit Report")

# --- Handle form submission with email validation ---
if submitted:
    if not name or not email or not location or not description:
        st.error("⚠️ Please fill out all required fields before submitting.")
    elif not re.match(email_pattern, email):
        st.error("⚠️ Please enter a valid email address.")
    else:
        report = pd.DataFrame([{
            "Name": name,
            "Email": email,
            "Issue Type": issue_type,
            "Location": location,
            "Description": description,
            "Upvotes": 0,
            "Downvotes": 0,
            "Voters": "",
            "Notified": False
        }])
        if os.path.exists(file_path):
            df = pd.read_csv(file_path)
            df = pd.concat([df, report], ignore_index=True)
        else:
            df = report
        df.to_csv(file_path, index=False)
        st.success("✅ Thank you! Your report has been submitted and saved permanently.")

# --- Display all past reports with voting ---
st.markdown("---")
st.subheader("All Past Reports")

if os.path.exists(file_path):
    df_all = pd.read_csv(file_path)

    # Ensure vote columns exist
    for col in ["Upvotes", "Downvotes", "Voters", "Notified"]:
        if col not in df_all.columns:
            if col == "Voters":
                df_all[col] = ""
            elif col == "Notified":
                df_all[col] = False
            else:
                df_all[col] = 0

    # --- Filters ---
    issue_filter = st.selectbox("Filter by Issue Type", ["All"] + df_all["Issue Type"].unique().tolist())
    location_filter = st.text_input("Filter by Location (partial match)")
    user_email = st.text_input("Enter your email to vote (required)")

    filtered_df = df_all.copy()
    if issue_filter != "All":
        filtered_df = filtered_df[filtered_df["Issue Type"] == issue_filter]
    if location_filter:
        filtered_df = filtered_df[filtered_df["Location"].str.contains(location_filter, case=False, na=False)]

    # Sort by net votes
    filtered_df["NetVotes"] = filtered_df["Upvotes"].fillna(0) - filtered_df["Downvotes"].fillna(0)
    filtered_df = filtered_df.sort_values(by="NetVotes", ascending=False).reset_index(drop=True)

    # --- Display reports with voting buttons and email validation ---
    for idx, row in filtered_df.iterrows():
        st.markdown(f"**{row['Issue Type']}** at {row['Location']}")
        st.write(f"{row['Description']}")
        st.write(f"Reported by: {row['Name']} | Upvotes: {row['Upvotes']} | Downvotes: {row['Downvotes']}")

        col1, col2 = st.columns([1, 1])
        voted_emails = str(row.get("Voters", "")).split(",") if row.get("Voters") else []

        with col1:
            upvote_key = f"upvote_{idx}_{st.session_state.vote_trigger}"
            if st.button("👍 Upvote", key=upvote_key):
                if not user_email:
                    st.warning("⚠️ Enter your email to vote.")
                elif not re.match(email_pattern, user_email):
                    st.warning("⚠️ Enter a valid email to vote.")
                elif user_email in voted_emails:
                    st.warning("⚠️ You have already voted on this report.")
                else:
                    df_all.loc[df_all.index == row.name, "Upvotes"] += 1
                    voted_emails.append(user_email)
                    df_all.loc[df_all.index == row.name, "Voters"] = ",".join(voted_emails)
                    df_all.to_csv(file_path, index=False)
                    st.session_state.vote_trigger += 1

        with col2:
            downvote_key = f"downvote_{idx}_{st.session_state.vote_trigger}"
            if st.button("👎 Downvote", key=downvote_key):
                if not user_email:
                    st.warning("⚠️ Enter your email to vote.")
                elif not re.match(email_pattern, user_email):
                    st.warning("⚠️ Enter a valid email to vote.")
                elif user_email in voted_emails:
                    st.warning("⚠️ You have already voted on this report.")
                else:
                    df_all.loc[df_all.index == row.name, "Downvotes"] += 1
                    voted_emails.append(user_email)
                    df_all.loc[df_all.index == row.name, "Voters"] = ",".join(voted_emails)
                    df_all.to_csv(file_path, index=False)
                    st.session_state.vote_trigger += 1
else:
    st.write("No reports submitted yet.")

# --- Representative Inbox (Password Protected) ---
rep_password = "rep123"  # change this to your preferred representative password
with st.expander("Representative Inbox (Password Protected)"):
    entered_rep_pass = st.text_input("Enter representative password", type="password", key="rep_pass")
    if entered_rep_pass == rep_password:
        if os.path.exists(file_path):
            df_all = pd.read_csv(file_path)
            df_all["Upvotes"] = df_all["Upvotes"].fillna(0)

            if "Notified" not in df_all.columns:
                df_all["Notified"] = False

            escalated_reports = df_all[df_all["Upvotes"] >= ESCALATION_THRESHOLD]

            st.subheader(f"Escalated Issues (≥ {ESCALATION_THRESHOLD} Upvotes)")
            if not escalated_reports.empty:
                for idx, row in escalated_reports.iterrows():
                    st.markdown(f"**{row['Issue Type']}** at {row['Location']}")
                    st.write(f"{row['Description']}")
                    st.write(f"Reported by: {row['Name']} | Upvotes: {row['Upvotes']} | Downvotes: {row['Downvotes']}")

                    if row["Notified"]:
                        st.info("✅ Already sent to representative")
                    else:
                        notify_key = f"notify_{idx}_{st.session_state.vote_trigger}"
                        if st.button("📨 Notify Representative", key=notify_key):
                            df_all.loc[df_all.index == row.name, "Notified"] = True
                            df_all.to_csv(file_path, index=False)
                            st.success("📬 Report marked as sent to representative")
                            st.session_state.vote_trigger += 1  # triggers rerender
            else:
                st.write("No issues have reached the escalation threshold yet.")
        else:
            st.write("No reports submitted yet.")
    elif entered_rep_pass:
        st.error("❌ Incorrect representative password.")