import streamlit as st
from auth import supabase
from voice import get_voice_embedding


def show_voice_register(student):
    st.subheader("Register your voice")
    st.write('Speak clearly: "Present, this is my voice for attendance in my class"')

    consent = st.checkbox("I agree to store my voice data for attendance")
    audio = st.audio_input("Record your voice")

    if st.button("Save Voice"):
        if not (consent and audio):
            st.warning("Please give consent and record your voice")
            return

        embedding = get_voice_embedding(audio)
        if embedding is None:
            st.error("Recording is too short. Please speak for a few seconds")
            return

        supabase.table("students").update({"voice_embedding": embedding}).eq(
            "student_id", student["student_id"]
        ).execute()
        st.success("Voice registered successfully!")