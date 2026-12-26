import streamlit as st


def open_page(page):
    st.session_state.page = page


def show_home():
    st.markdown("<h1 style='text-align:center'>🎓 Intelligent AI Attendance</h1>", unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center'>Smart attendance using face and voice recognition</p>",
        unsafe_allow_html=True,
    )

    student_col, teacher_col = st.columns(2)

    with student_col:
        with st.container(border=True):
            st.subheader("🧑‍🎓 I'm a Student")
            st.write("Log in with your face and join subjects.")
            st.button("Student Portal", type="primary", width="stretch", on_click=open_page, args=("student",))

    with teacher_col:
        with st.container(border=True):
            st.subheader("🧑‍🏫 I'm a Teacher")
            st.write("Create subjects and take attendance.")
            st.button("Teacher Portal", type="primary", width="stretch", on_click=open_page, args=("teacher",))