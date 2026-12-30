import streamlit as st
from auth import register_teacher, login_teacher, is_valid_invite
from subjects import get_subjects
from student_portal import show_student_portal
from teacher_attendance import show_attendance
from records import show_records
from voice_attendance import show_voice_attendance
from manage_subjects import show_manage_subjects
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

    options = ["📸 Take Attendance", "📚 Manage Subjects", "📊 Records", "🔔 Requests"]
    section = st.segmented_control(
        "Menu", options, default=options[0], key="teacher_menu", label_visibility="collapsed"
    ) or options[0]
    st.divider()

    if section == options[1]:
        show_manage_subjects(teacher["teacher_id"])
    else:
        my_subjects = get_subjects(teacher["teacher_id"])
        if section == options[0]:
            show_attendance(my_subjects)
            st.divider()
            show_voice_attendance(my_subjects)
        elif section == options[2]:
            show_records(my_subjects)
        else:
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