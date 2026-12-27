import pandas as pd
import streamlit as st
from auth import supabase


def show_recovery(present, total):
    if 4 * present < 3 * total:
        needed = 3 * total - 4 * present
        st.warning(f"Below 75%. Attend the next {needed} lectures in a row to reach 75%")
    else:
        can_miss = (4 * present) // 3 - total
        if can_miss:
            st.success(f"Great! Even if you miss the next {can_miss} lectures, you will stay at 75% or more")
        else:
            st.info("Don't miss the next lecture to stay at 75%")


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
        present, total = int(row["sum"]), int(row["count"])
        percent = present * 100 // total
        with st.container(border=True):
            st.write(f"**{subject}**")
            st.progress(percent, text=f"{percent}% ({present} of {total} lectures)")
            show_recovery(present, total)