import time
import streamlit as st
from face import get_face_embeddings
from attendance import get_enrolled_students, find_matches, save_attendance


def show_attendance(subjects):
    st.subheader("Take Attendance")
    if not subjects:
        st.info("Create a subject first")
        return

    options = {f"{s['subject_code']}: {s['name']}": s["subject_id"] for s in subjects}
    subject_id = options[st.selectbox("Choose subject", list(options))]
    lecture_no = st.number_input("Lecture number", min_value=1, max_value=10, value=1, key="face_lecture")
    photo = st.camera_input("Take a classroom photo", key="class_photo")

    if st.button("Find Present Students"):
        if not photo:
            st.warning("Please take a photo")
            return
        students = get_enrolled_students(subject_id)
        if not students:
            st.info("No students have joined this subject")
            return
        present, doubtful = find_matches(students, get_face_embeddings(photo))
        st.session_state.result = (subject_id, students, present, doubtful, time.time())

    result = st.session_state.get("result")
    if not (result and result[0] == subject_id):
        return

    _, students, present, doubtful, run_id = result
    confirmed = set()
    for s in students:
        label = f"{s['name']} (Roll No: {s.get('roll_no') or '-'})"
        if s["student_id"] in present:
            st.write(f"{label}: ✅ Present")
        elif s["student_id"] in doubtful:
            st.warning(f"{label}: 🔍 Doubtful match. Please check")
            if st.checkbox("Yes, this student is present", key=f"doubt_{run_id}_{s['student_id']}"):
                confirmed.add(s["student_id"])
        else:
            st.write(f"{label}: ❌ Absent")

    if st.button("Save Attendance"):
        save_attendance(subject_id, students, present | confirmed, lecture_no)
        del st.session_state["result"]
        st.success("Attendance saved!")