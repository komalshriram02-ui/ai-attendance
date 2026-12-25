import streamlit as st
from auth import register_teacher, login_teacher

st.title("Intelligent AI Attendance")
st.write("Attendance system using Face and Voice Recognition")

role = st.radio("Who are you?", ["Teacher", "Student"])

if role == "Student":
    st.header("Student Portal")

elif "teacher" in st.session_state:
    st.header("Teacher Portal")
    st.success(f"Welcome, {st.session_state.teacher['name']}!")
    if st.button("Logout"):
        del st.session_state["teacher"]
        st.rerun()

else:
    st.header("Teacher Portal")
    login_tab, register_tab = st.tabs(["Login", "Register"])

    with login_tab:
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", max_chars=64, key="login_pass")
        if st.button("Login"):
            teacher = login_teacher(username.strip(), password)
            if teacher:
                st.session_state.teacher = teacher
                st.rerun()
            else:
                st.error("Invalid username or password")

    with register_tab:
        name = st.text_input("Full name", key="reg_name")
        new_user = st.text_input("Username", key="reg_user")
        new_pass = st.text_input("Password", type="password", max_chars=64, key="reg_pass")
        if st.button("Register"):
            if not (name.strip() and new_user.strip() and new_pass):
                st.warning("Please fill in all the details")
            elif register_teacher(name.strip(), new_user.strip(), new_pass):
                st.success("Account created! Please log in from the Login tab")
            else:
                st.error("This username already exists")