import streamlit as st
from auth import supabase
from attendance import get_enrolled_students
from delete_data import get_latest_request


@st.fragment(run_every="30s")
def student_notifications(student_id):
    last = get_latest_request(student_id)
    if not last:
        return

    messages = {
        "pending": "Your data deletion request is waiting for teacher approval",
        "approved": "Your request was approved. Face and voice data are deleted",
        "rejected": "Your data deletion request was rejected",
    }
    message = messages[last["status"]]
    st.info(f"🔔 {message}")

    key = f"seen_{last['request_id']}_{last['status']}"
    if key not in st.session_state:
        st.session_state[key] = True
        st.toast(message, icon="🔔")


@st.fragment(run_every="30s")
def teacher_notifications(subjects):
    ids = set()
    for subject in subjects:
        ids.update(s["student_id"] for s in get_enrolled_students(subject["subject_id"]))
    if not ids:
        return

    pending = (
        supabase.table("deletion_requests")
        .select("request_id")
        .eq("status", "pending")
        .in_("student_id", list(ids))
        .execute()
        .data
    )
    if not pending:
        return

    st.warning(f"🔔 {len(pending)} new data deletion request(s). See the section at the bottom")
    if st.button("Show requests", key="show_requests"):
        st.rerun()

    newest = max(r["request_id"] for r in pending)
    if st.session_state.get("seen_request") != newest:
        st.session_state.seen_request = newest
        st.toast("New data deletion request", icon="🔔")