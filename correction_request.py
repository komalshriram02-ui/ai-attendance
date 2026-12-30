from datetime import datetime, timedelta, timezone
import streamlit as st
from auth import supabase
from mailer import send_email

IST = timezone(timedelta(hours=5, minutes=30))


def lecture_label(log):
    date = datetime.fromisoformat(log["marked_at"]).astimezone(IST).strftime("%d-%m-%Y")
    return f"{log['subjects']['subject_code']} | {date} | Lecture {log['lecture_no']}"


def show_correction_request(student):
    with st.expander("📝 Attendance correction request"):
        history = (
            supabase.table("correction_requests")
            .select("log_id, status, attendance_logs(marked_at, lecture_no, subjects(subject_code))")
            .eq("student_id", student["student_id"])
            .order("request_id", desc=True)
            .execute()
            .data
        )
        requested = {r["log_id"] for r in history}

        absent = (
            supabase.table("attendance_logs")
            .select("log_id, marked_at, lecture_no, subjects(subject_code, teachers(email))")
            .eq("student_id", student["student_id"])
            .eq("is_present", False)
            .execute()
            .data
        )
        options = {lecture_label(log): log for log in absent if log["log_id"] not in requested}

        if options:
            choice = st.selectbox("Which lecture were you wrongly marked absent in?", list(options))
            reason = st.text_area("Reason", max_chars=200, key="correction_reason")
            if st.button("Send correction request"):
                if not reason.strip():
                    st.warning("Please write a reason")
                else:
                    log = options[choice]
                    supabase.table("correction_requests").insert(
                        {"log_id": log["log_id"], "student_id": student["student_id"], "reason": reason.strip()}
                    ).execute()
                    send_email(
                        log["subjects"]["teachers"]["email"],
                        "New attendance correction request",
                        f"{student['name']} has sent a correction request for {choice}.\n"
                        "Please log in to the Teacher Portal to review it.",
                    )
                    st.rerun()
        else:
            st.info("No absent entry to correct")

        for r in history:
            st.write(f"{lecture_label(r['attendance_logs'])}: **{r['status'].title()}**")