import io
import segno
import streamlit as st
from auth import supabase
from subjects import create_subject, get_subjects
from qr_share import APP_URL


def get_counts(subject_id):
    students = (
        supabase.table("subject_students").select("student_id").eq("subject_id", subject_id).execute().data
    )
    logs = (
        supabase.table("attendance_logs").select("marked_at, lecture_no").eq("subject_id", subject_id).execute().data
    )
    classes = {(log["marked_at"][:10], log["lecture_no"]) for log in logs}
    return len(students), len(classes)


@st.dialog("Scan to Join")
def share_dialog(subject):
    link = f"{APP_URL}/?code={subject['subject_code']}"
    image = io.BytesIO()
    segno.make(link).save(image, kind="png", scale=8, border=4)
    st.write(f"**{subject['name']}**")
    st.image(image.getvalue(), width=250)
    st.code(subject["subject_code"])
    st.code(link)


def show_manage_subjects(teacher_id):
    st.subheader("Manage Subjects")

    with st.expander("➕ Create New Subject"):
        code = st.text_input("Subject code")
        name = st.text_input("Subject name")
        section = st.text_input("Section")
        if st.button("Create Subject", type="primary"):
            if not (code.strip() and name.strip() and section.strip()):
                st.warning("Please fill in all the details")
            elif create_subject(teacher_id, code.strip().upper(), name.strip(), section.strip()):
                st.success("Subject created!")
            else:
                st.error("This subject code already exists")

    subjects = get_subjects(teacher_id)
    if not subjects:
        st.info("No subjects yet")

    for s in subjects:
        students, classes = get_counts(s["subject_id"])
        with st.container(border=True):
            st.markdown(f"### {s['name']}")
            st.write(f"Code: `{s['subject_code']}` | Section: {s['section']}")
            left, right = st.columns(2)
            left.metric("👥 Students", students)
            right.metric("📅 Classes Held", classes)
            if st.button("🔗 Share Code", key=f"share_{s['subject_id']}"):
                share_dialog(s)