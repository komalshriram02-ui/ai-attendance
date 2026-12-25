import streamlit as st
from face import get_face_embeddings
from students import register_student


def show_student_portal():
    st.header("Student Portal")
    st.subheader("Register your face")

    name = st.text_input("Your full name", key="student_name")
    consent = st.checkbox("I agree to store my face data for attendance")
    photo = st.camera_input("Take a photo")

    if st.button("Register Face"):
        if not (name.strip() and consent and photo):
            st.warning("Please enter your name, give consent and take a photo")
            return

        embeddings = get_face_embeddings(photo)
        if len(embeddings) != 1:
            st.error("Exactly one face should be visible. Please take the photo again")
        elif register_student(name.strip(), embeddings[0]):
            st.success("Face registered successfully!")
        else:
            st.error("This face is already registered")