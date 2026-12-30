import streamlit as st
from auth import supabase
from mailer import send_email
from correction_request import lecture_label


def decide(request, status):
    if status == "approved":
        supabase.table("attendance_logs").update({"is_present": True}).eq("log_id", request["log_id"]).execute()
    supabase.table("correction_requests").update({"status": status}).eq(
        "request_id", request["request_id"]
    ).execute()
    send_email(
        request["students"]["email"],
        f"Your correction request was {status}",
        f"Hello {request['students']['name']},\n\n"
        f"Your correction request for {lecture_label(request['attendance_logs'])} was {status}.",
    )


def show_correction_review(subjects):
    st.subheader("Attendance Correction Requests")
    my_ids = {s["subject_id"] for s in subjects}
    pending = (
        supabase.table("correction_requests")
        .select(
            "request_id, log_id, reason, students(name, roll_no, email), "
            "attendance_logs(subject_id, marked_at, lecture_no, subjects(subject_code))"
        )
        .eq("status", "pending")
        .execute()
        .data
    )
    requests = [r for r in pending if r["attendance_logs"]["subject_id"] in my_ids]
    if not requests:
        st.info("No pending requests")
        return

    for r in requests:
        with st.container(border=True):
            st.write(f"**{r['students']['name']}** (Roll No: {r['students']['roll_no'] or '-'})")
            st.write(lecture_label(r["attendance_logs"]))
            st.text(f"Reason: {r['reason']}")
            left, right = st.columns(2)
            if left.button("Approve", key=f"c_approve_{r['request_id']}", type="primary"):
                decide(r, "approved")
                st.rerun()
            if right.button("Reject", key=f"c_reject_{r['request_id']}"):
                decide(r, "rejected")
                st.rerun()