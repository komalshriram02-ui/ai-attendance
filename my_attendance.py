import pandas as pd
import streamlit as st
from auth import supabase


def show_my_attendance(student):
    st.subheader("My Attendance")

    logs = (
        supabase.table("attendance_logs")
        .select("is_present, subjects(subject_code)")
        .eq("student_id", student["student_id"])
        .execute()
        .data
    )
    if not logs:
        st.info("No attendance recorded yet")
        return

    table = pd.DataFrame(
        {"Subject": log["subjects"]["subject_code"], "Present": log["is_present"]}
        for log in logs
    )
    summary = table.groupby("Subject")["Present"].agg(["sum", "count"])

    for code, row in summary.iterrows():
        percent = row["sum"] / row["count"] * 100
        st.metric(code, f"{percent:.0f}%", f"{row['sum']} of {row['count']} lectures", delta_color="off", delta_arrow="off")
        if percent < 75:
            st.warning("Attendance is below 75%")

    st.bar_chart(summary["sum"] / summary["count"] * 100)