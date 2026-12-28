import streamlit as st
from auth import register_teacher, login_teacher, is_valid_invite
from subjects import create_subject, get_subjects
from student_portal import show_student_portal
from teacher_attendance import show_attendance
from records import show_records
from voice_attendance import show_voice_attendance
from qr_share import show_qr
from delete_requests import show_delete_requests
from notifications import teacher_notifications
from home import show_home, open_page

st.set_page_config(page_title="Intelligent AI Attendance", page_icon="🎓")

if "code" in st.query_params and "page" not in st.session_state:
    st.session_state.page = "student"

page = st.session_state.get("page", "home")

if page == "home":
    show_home()
    st.stop()

st.button("← Back to Home", on_click=open_page, args=("home",))

if page == "student":
    show_student_portal()

elif "teacher" in st.session_state:
    teacher = st.session_state.teacher
    st.header("Teacher Portal")
    st.success(f"Welcome, {teacher['name']}!")
    teacher_notifications(get_subjects(teacher["teacher_id"]))
    if st.button("Logout"):
        del st.session_state["teacher"]
        st.rerun()

    st.subheader("Create Subject")
    code = st.text_input("Subject code")
    subject_name = st.text_input("Subject name")
    section = st.text_input("Section")
    if st.button("Create Subject"):
        if not (code.strip() and subject_name.strip() and section.strip()):
            st.warning("Please fill in all the details")
        elif create_subject(teacher["teacher_id"], code.strip().upper(), subject_name.strip(), section.strip()):
            st.success("Subject created!")
        else:
            st.error("This subject code already exists")

    st.subheader("My Subjects")
    my_subjects = get_subjects(teacher["teacher_id"])
    if my_subjects:
        for s in my_subjects:
            st.write(f"**{s['subject_code']}**: {s['name']} (Section {s['section']})")
    else:
        st.info("No subjects yet")
    show_qr(my_subjects)
    show_attendance(my_subjects)
    show_voice_attendance(my_subjects)
    show_records(my_subjects)
    show_delete_requests(my_subjects)

else:
    st.header("Teacher Portal")
    login_tab, register_tab = st.tabs(["Login", "Register"])

    with login_tab:
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", max_chars=64, key="login_pass")
        if st.button("Login", type="primary"):
            teacher = login_teacher(username.strip(), password)
            if teacher:
                st.session_state.teacher = teacher
                st.rerun()
            else:
                st.error("Invalid username or password")

    with register_tab:
        name = st.text_input("Full name", key="reg_name")
        new_user = st.text_input("Username", key="reg_user")
        email = st.text_input("Email (for notifications, optional)", key="reg_email")
        new_pass = st.text_input("Password", type="password", max_chars=64, key="reg_pass")
        invite = st.text_input("Teacher invite code", type="password", key="reg_invite")
        if st.button("Register", type="primary"):
            mail = email.strip()
            if not (name.strip() and new_user.strip() and new_pass):
                st.warning("Please fill in all the details")
            elif mail and "@" not in mail:
                st.warning("Please enter a valid email")
            elif not is_valid_invite(invite):
                st.error("Invalid invite code")
            elif register_teacher(name.strip(), new_user.strip(), new_pass, mail):
                st.success("Account created! Please log in from the Login tab")
            else:
                st.error("This username already exists")