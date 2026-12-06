
import streamlit as st
import pandas as pd

from datetime import date, timedelta

from database import (
    initialize_database,
    add_application,
    get_applications,
    update_status,
    delete_application
)


# -------------------- CONFIGURATION --------------------

STATUSES = [
    "Applied",
    "Assessment",
    "Interview",
    "Offer",
    "Rejected"
]


# -------------------- DASHBOARD METRICS --------------------

def show_metrics(df):
    total = len(df)
    interviews = len(df[df["status"] == "Interview"])
    offers = len(df[df["status"] == "Offer"])
    rejected = len(df[df["status"] == "Rejected"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Applications", total)
    col2.metric("Interviews", interviews)
    col3.metric("Offers", offers)
    col4.metric("Rejected", rejected)


# -------------------- ANALYTICS --------------------

def show_analytics(df):
    st.subheader("📊 Application Analytics")

    if df.empty:
        st.info("Add applications to view analytics.")
        return

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Applications by Status**")

        status_counts = (
            df["status"]
            .value_counts()
            .reindex(STATUSES, fill_value=0)
        )

        st.bar_chart(status_counts)

    with col2:
        st.markdown("**Applications Over Time**")

        date_counts = (
            df.groupby("applied_date")
            .size()
            .sort_index()
        )

        st.line_chart(date_counts)


# -------------------- FOLLOW-UP REMINDERS --------------------

def show_followups(df):
    st.subheader("📅 Upcoming Follow-ups")

    if df.empty:
        st.info("No applications available.")
        return

    today = date.today()
    next_week = today + timedelta(days=7)

    followups = df[
        df["follow_up_date"].notna()
        & (df["follow_up_date"] != "")
        & (df["follow_up_date"] >= today.isoformat())
        & (df["follow_up_date"] <= next_week.isoformat())
    ].copy()

    if followups.empty:
        st.success("No follow-ups due in the next 7 days.")
    else:
        st.dataframe(
            followups[
                ["company", "role", "status", "follow_up_date"]
            ],
            use_container_width=True,
            hide_index=True
        )


# -------------------- ADD APPLICATION --------------------

def add_application_form():
    st.subheader("➕ Add New Application")

    with st.form("application_form", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:
            company = st.text_input("Company Name *")
            role = st.text_input("Job Role *")
            location = st.text_input("Location")
            job_url = st.text_input("Job Posting URL")

        with col2:
            applied_date = st.date_input(
                "Application Date",
                value=date.today()
            )

            status = st.selectbox(
                "Application Status",
                STATUSES
            )

            follow_up_date = st.date_input(
                "Follow-up Date (Optional)",
                value=None
            )

        notes = st.text_area("Additional Notes")

        submitted = st.form_submit_button(
            "Save Application",
            use_container_width=True
        )

        if submitted:

            if not company.strip() or not role.strip():
                st.error("Company name and job role are required.")

            elif (
                follow_up_date is not None
                and follow_up_date < applied_date
            ):
                st.error(
                    "Follow-up date cannot be before application date."
                )

            else:
                data = (
                    company.strip(),
                    role.strip(),
                    location.strip(),
                    job_url.strip(),
                    applied_date.isoformat(),
                    status,
                    (
                        follow_up_date.isoformat()
                        if follow_up_date else None
                    ),
                    notes.strip()
                )

                add_application(data)

                st.success("Application added successfully!")
                st.rerun()


# -------------------- MANAGE APPLICATIONS --------------------

def manage_applications(df):
    st.subheader("⚙️ Manage Applications")

    if df.empty:
        st.info("No applications found.")
        return

    selected_id = st.selectbox(
        "Select an application",
        df["id"].tolist(),
        format_func=lambda app_id: (
            f"{df.loc[df['id'] == app_id, 'company'].iloc[0]} - "
            f"{df.loc[df['id'] == app_id, 'role'].iloc[0]} "
            f"(ID: {app_id})"
        )
    )

    selected = df[df["id"] == selected_id].iloc[0]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Update Application Status**")

        new_status = st.selectbox(
            "New Status",
            STATUSES,
            index=STATUSES.index(selected["status"]),
            key=f"status_{selected_id}"
        )

        if st.button("Update Status"):
            if update_status(selected_id, new_status):
                st.success("Application status updated!")
                st.rerun()
            else:
                st.error("Application not found.")

    with col2:
        st.markdown("**Delete Application**")

        confirm_delete = st.checkbox(
            "I confirm deletion",
            key=f"delete_{selected_id}"
        )

        if st.button(
            "Delete Application",
            disabled=not confirm_delete
        ):
            if delete_application(selected_id):
                st.success("Application deleted!")
                st.rerun()
            else:
                st.error("Application not found.")


# -------------------- MAIN APPLICATION --------------------

def main():

    st.set_page_config(
        page_title="Job Application Tracker",
        page_icon="💼",
        layout="wide"
    )

    # Initialize database
    initialize_database()

    st.title("💼 Job Application Tracker")

    st.caption(
        "Manage applications, track interviews, "
        "and analyze your job search."
    )

    # Fetch records
    df = get_applications()

    # Dashboard metrics
    show_metrics(df)

    st.divider()

    # Application sections
    tab1, tab2, tab3 = st.tabs([
        "📊 Dashboard",
        "➕ Add Application",
        "⚙️ Manage Applications"
    ])

    # ---------------- DASHBOARD TAB ----------------

    with tab1:

        search = st.text_input(
            "🔍 Search by company or job role",
            placeholder="Enter company or job role..."
        )

        status_filter = st.selectbox(
            "Filter by status",
            ["All"] + STATUSES
        )

        filtered = df.copy()

        if search.strip():
            mask = (
                filtered["company"].str.contains(
                    search,
                    case=False,
                    na=False
                )
                |
                filtered["role"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            )

            filtered = filtered[mask]

        if status_filter != "All":
            filtered = filtered[
                filtered["status"] == status_filter
            ]

        st.subheader("📋 Application Records")

        display_columns = [
            "id",
            "company",
            "role",
            "location",
            "applied_date",
            "status",
            "follow_up_date"
        ]

        st.dataframe(
            filtered[display_columns],
            use_container_width=True,
            hide_index=True
        )

        # CSV Export
        st.download_button(
            label="📥 Download Applications CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="job_applications.csv",
            mime="text/csv",
            disabled=df.empty
        )

        st.divider()

        show_analytics(df)

        st.divider()

        show_followups(df)

    # ---------------- ADD APPLICATION TAB ----------------

    with tab2:
        add_application_form()

    # ---------------- MANAGE APPLICATIONS TAB ----------------

    with tab3:
        manage_applications(df)


# -------------------- ENTRY POINT --------------------

if __name__ == "__main__":
    main()
