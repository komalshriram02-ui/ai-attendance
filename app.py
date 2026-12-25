import streamlit as st

st.title("Intelligent AI Attendance")
st.write("Face aur Voice se attendance system")

role = st.radio("Aap kaun ho?", ["Teacher", "Student"])

if role == "Teacher":
    st.header("Teacher Portal")
else:
    st.header("Student Portal")