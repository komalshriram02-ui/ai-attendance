import streamlit as st
from auth import supabase
from attendance import get_enrolled_students
from mailer import send_email


def set_status(request_id, status, student):
    supabase.table("deletion_requests").update({"status": status}).eq("request_id", request_id).execute()
    send_email(
        student.get("email"),
        f"Your data deletion request was {status}",
        f"Hello {student['name']},\n\nYour data deletion request was {status} by a teacher.",
    )


def show_delete_requests(subjects):
    st.subheader("Data Deletion Requests")
    students = {}
    for subject in subjects:
        for s in get_enrolled_students(subject["subject_id"]):
            students[s["student_id"]] = s

    requests = []
    if students:
        requests = (
            supabase.table("deletion_requests")
            .select("*")
            .eq("status", "pending")
            .in_("student_id", list(students))
            .execute()
            .data
        )
    if not requests:
        st.info("No pending requests")
        return

    for r in requests:
        student = students[r["student_id"]]
        with st.container(border=True):
            st.write(f"**{student['name']}** (Roll No: {student['roll_no'] or '-'})")
            st.text(f"Reason: {r['reason']}")
            confirm = st.checkbox("I have verified this request", key=f"confirm_{r['request_id']}")
            approve_col, reject_col = st.columns(2)

            if approve_col.button("Approve", key=f"approve_{r['request_id']}", disabled=not confirm, type="primary"):
                supabase.table("students").update(
                    {"face_embedding": None, "voice_embedding": None}
                ).eq("student_id", r["student_id"]).execute()
                set_status(r["request_id"], "approved", student)
                st.rerun()

            if reject_col.button("Reject", key=f"reject_{r['request_id']}"):
                set_status(r["request_id"], "rejected", student)
                st.rerun()