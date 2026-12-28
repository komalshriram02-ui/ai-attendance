import streamlit as st
from auth import supabase
from mailer import send_email


def get_latest_request(student_id):
    result = (
        supabase.table("deletion_requests")
        .select("*")
        .eq("student_id", student_id)
        .order("request_id", desc=True)
        .limit(1)
        .execute()
    )
    return result.data[0] if result.data else None


def notify_teachers(student):
    rows = (
        supabase.table("subject_students")
        .select("subjects(teachers(email))")
        .eq("student_id", student["student_id"])
        .execute()
        .data
    )
    emails = {row["subjects"]["teachers"]["email"] for row in rows}
    for email in emails:
        send_email(
            email,
            "New data deletion request",
            f"{student['name']} (Roll No: {student.get('roll_no') or '-'}) has sent a data deletion request.\n"
            "Please log in to the Teacher Portal to review it.",
        )


def show_delete_data(student):
    with st.expander("🔒 Privacy: Manage my data"):
        if st.button("Delete voice data"):
            supabase.table("students").update({"voice_embedding": None}).eq(
                "student_id", student["student_id"]
            ).execute()
            st.success("Voice data deleted")

        st.write("**Request to delete face and voice data**")
        st.caption("A teacher must approve it. Your attendance record will be kept.")

        last = get_latest_request(student["student_id"])
        if last and last["status"] == "pending":
            st.info("Your request is waiting for teacher approval")
            return
        if last and last["status"] == "rejected":
            st.warning("Your last request was rejected")

        reason = st.text_area("Reason", max_chars=200, key="delete_reason")
        if st.button("Send request"):
            if not reason.strip():
                st.warning("Please write a reason")
            else:
                supabase.table("deletion_requests").insert(
                    {"student_id": student["student_id"], "reason": reason.strip()}
                ).execute()
                notify_teachers(student)
                st.rerun()