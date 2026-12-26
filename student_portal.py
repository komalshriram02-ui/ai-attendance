import streamlit as st
from face import get_face_embeddings
from students import register_student, find_student_by_face
from enroll import join_subject, get_student_subjects
from voice_register import show_voice_register
from my_attendance import show_my_attendance


def show_student_portal():
    st.header("Student Portal")

    if "student" in st.session_state:
        show_dashboard(st.session_state.student)
        return

    action = st.radio("Choose an option", ["Login", "Register"])
    if action == "Login":
        show_login()
    else:
        show_register()


def show_login():
    photo = st.camera_input("Take a photo to log in", key="login_photo")
    if st.button("Login with Face"):
        if not photo:
            st.warning("Please take a photo")
            return

        embeddings = get_face_embeddings(photo)
        if len(embeddings) != 1:
            st.error("Exactly one face should be visible. Please take the photo again")
            return

        student = find_student_by_face(embeddings[0])
        if student:
            st.session_state.student = student
            st.rerun()
        else:
            st.error("Face not recognized. Please register first")


def show_register():
    name = st.text_input("Your full name", key="student_name")
    consent = st.checkbox("I agree to store my face data for attendance")
    photo = st.camera_input("Take a photo", key="register_photo")

    if st.button("Register Face"):
        if not (name.strip() and consent and photo):
            st.warning("Please enter your name, give consent and take a photo")
            return

        embeddings = get_face_embeddings(photo)
        if len(embeddings) != 1:
            st.error("Exactly one face should be visible. Please take the photo again")
        elif register_student(name.strip(), embeddings[0]):
            st.success("Face registered successfully! Now choose Login")
        else:
            st.error("This face is already registered")


def show_dashboard(student):
    st.success(f"Welcome, {student['name']}!")
    if st.button("Logout", key="student_logout"):
        del st.session_state["student"]
        st.rerun()

    show_voice_register(student)
    st.subheader("Join a Subject")

    code = st.text_input("Enter subject code", value=st.query_params.get("code", ""))
    if st.button("Join Subject"):
        result = join_subject(student["student_id"], code.strip().upper())
        if result == "joined":
            st.success("Subject joined!")
        elif result == "already":
            st.info("You have already joined this subject")
        else:
            st.error("Invalid subject code")

    st.subheader("My Subjects")
    subjects = get_student_subjects(student["student_id"])
    if subjects:
        for s in subjects:
            st.write(f"**{s['subject_code']}**: {s['name']} (Section {s['section']})")
    else:
        st.info("No subjects joined yet")
    show_my_attendance(student)