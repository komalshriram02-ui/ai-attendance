import streamlit as st
from face import get_face_embeddings, get_face_and_eye_ratio, is_same_face
from students import register_student, find_student_by_face, is_roll_taken
from enroll import join_subject, get_student_subjects
from voice_register import show_voice_register
from my_attendance import show_my_attendance
from delete_data import show_delete_data
from notifications import student_notifications
from correction_request import show_correction_request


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
    open_photo = st.camera_input("Step 1: Take a photo with eyes OPEN", key="login_open")
    closed_photo = st.camera_input("Step 2: Take a photo with eyes CLOSED", key="login_closed")

    if st.button("Login with Face"):
        if not (open_photo and closed_photo):
            st.warning("Please take both photos")
            return

        opened = get_face_and_eye_ratio(open_photo)
        closed = get_face_and_eye_ratio(closed_photo)
        if not (opened and closed):
            st.error("Exactly one face should be visible in both photos")
            return

        if not (is_same_face(opened[0], closed[0], 0.6) and closed[1] < opened[1] * 0.75):
            st.error("Liveness check failed. Keep eyes open in step 1 and closed in step 2")
            return

        student = find_student_by_face(opened[0])
        if student:
            st.session_state.student = student
            st.rerun()
        else:
            st.error("Face not recognized. Please register first")


def show_register():
    name = st.text_input("Your full name", key="student_name")
    roll_no = st.text_input("Roll number", key="student_roll")
    email = st.text_input("Email (for notifications, optional)", key="student_email")
    consent = st.checkbox("I agree to store my face data for attendance")
    photo = st.camera_input("Take a photo", key="register_photo")

    if st.button("Register Face"):
        roll = roll_no.strip().upper()
        mail = email.strip()
        if not (name.strip() and roll and consent and photo):
            st.warning("Please enter your name and roll number, give consent and take a photo")
            return
        if mail and "@" not in mail:
            st.warning("Please enter a valid email")
            return

        embeddings = get_face_embeddings(photo)
        if len(embeddings) != 1:
            st.error("Exactly one face should be visible. Please take the photo again")
        elif is_roll_taken(roll, name.strip()):
            st.error("This roll number is already registered")
        elif register_student(name.strip(), embeddings[0], roll, mail):
            st.success("Face registered successfully! Now choose Login")
        else:
            st.error("This face is already registered")


def show_dashboard(student):
    st.success(f"Welcome, {student['name']}!")
    student_notifications(student["student_id"])
    if st.button("Logout", key="student_logout"):
        del st.session_state["student"]
        st.rerun()

    options = ["📊 My Attendance", "📚 Subjects", "🎙️ Voice", "🔔 Requests"]
    start = options[1] if "code" in st.query_params else options[0]
    section = st.segmented_control(
        "Menu", options, default=start, key="student_menu", label_visibility="collapsed"
    ) or start
    st.divider()

    if section == options[0]:
        show_my_attendance(student)
    elif section == options[1]:
        show_subjects(student)
    elif section == options[2]:
        show_voice_register(student)
    else:
        show_correction_request(student)
        show_delete_data(student)


def show_subjects(student):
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
            with st.container(border=True):
                st.write(f"**{s['subject_code']}**: {s['name']} (Section {s['section']})")
    else:
        st.info("No subjects joined yet")