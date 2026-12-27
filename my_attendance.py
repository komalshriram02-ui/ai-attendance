import pandas as pd
import streamlit as st
from auth import supabase


def show_my_attendance(student):
    st.subheader("My Attendance")
    st.write(f"**Roll No:** {student.get('roll_no') or 'Not set'}")

    logs = (
        supabase.table("attendance_logs")
        .select("is_present, subjects(subject_code, name)")
        .eq("student_id", student["student_id"])
        .execute()
        .data
    )
    if not logs:
        st.info("No attendance recorded yet")
        return

    table = pd.DataFrame(
        {
            "Subject": f"{log['subjects']['subject_code']}: {log['subjects']['name']}",
            "Present": log["is_present"],
        }
        for log in logs
    )
    summary = table.groupby("Subject")["Present"].agg(["sum", "count"])

    for subject, row in summary.iterrows():
        percent = int(row["sum"] / row["count"] * 100)
        with st.container(border=True):
            st.write(f"**{subject}**")
            st.progress(percent, text=f"{percent}% ({row['sum']} of {row['count']} lectures)")
            if percent < 75:
                st.warning("Attendance is below 75%")