import streamlit as st
from voice import get_voice_embedding, voice_similarity
from attendance import get_enrolled_students, save_attendance


def show_voice_attendance(subjects):
    st.subheader("Voice Attendance")
    if not subjects:
        return

    options = {f"{s['subject_code']}: {s['name']}": s["subject_id"] for s in subjects}
    subject_id = options[st.selectbox("Choose subject", list(options), key="voice_subject")]
    lecture_no = st.number_input("Lecture number", min_value=1, max_value=10, value=1, key="voice_lecture")
    students = get_enrolled_students(subject_id)
    present = st.session_state.setdefault(f"voice_present_{subject_id}_{lecture_no}", set())

    audio = st.audio_input("Record one student's voice", key="class_audio")
    if st.button("Identify Student"):
        known = [s for s in students if s["voice_embedding"]]
        embedding = get_voice_embedding(audio) if audio else None
        if not known:
            st.info("No student has registered a voice for this subject")
        elif embedding is None:
            st.warning("Please record at least a few seconds of speech")
        else:
            best = max(known, key=lambda s: voice_similarity(s["voice_embedding"], embedding))
            score = voice_similarity(best["voice_embedding"], embedding)
            if score >= 0.75:
                present.add(best["student_id"])
                st.success(f"{best['name']} marked present (match: {score:.2f})")
            else:
                st.error(f"Voice not recognized (match: {score:.2f})")

    for s in students:
        status = "✅ Present" if s["student_id"] in present else "❌ Absent"
        st.write(f"{s['name']}: {status}")

    if students and st.button("Save Voice Attendance"):
        save_attendance(subject_id, students, present, lecture_no)
        present.clear()
        st.success("Attendance saved!")