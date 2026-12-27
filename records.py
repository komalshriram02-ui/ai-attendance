from datetime import datetime, timedelta, timezone
import pandas as pd
import streamlit as st
from auth import supabase

IST = timezone(timedelta(hours=5, minutes=30))


def show_records(subjects):
    st.subheader("Attendance Records")
    if not subjects:
        return

    options = {f"{s['subject_code']}: {s['name']}": s["subject_id"] for s in subjects}
    subject_id = options[st.selectbox("Choose subject", list(options), key="record_subject")]

    logs = (
        supabase.table("attendance_logs")
        .select("marked_at, lecture_no, is_present, students(name, roll_no)")
        .eq("subject_id", subject_id)
        .order("marked_at", desc=True)
        .execute()
        .data
    )
    if not logs:
        st.info("No attendance saved yet")
        return

    rows = [
        {
            "Date & Time": datetime.fromisoformat(log["marked_at"]).astimezone(IST).strftime("%d-%m-%Y %I:%M %p"),
            "Lecture": log["lecture_no"],
            "Roll No": log["students"]["roll_no"],
            "Student": log["students"]["name"],
            "Status": "Present" if log["is_present"] else "Absent",
        }
        for log in logs
    ]
    table = pd.DataFrame(rows)
    st.dataframe(table, hide_index=True)
    st.download_button("Download CSV", table.to_csv(index=False), "attendance.csv", "text/csv")

    st.subheader("Attendance Percentage")
    present = table["Status"] == "Present"
    report = (present.groupby(table["Student"]).mean() * 100).round()
    st.bar_chart(report)

    low = report[report < 75]
    if low.empty:
        st.success("All students have 75% or more attendance")
    else:
        st.warning("Students below 75% attendance")
        for name, percent in low.items():
            st.write(f"{name}: {percent:.0f}%")