import streamlit as st
from attendance import get_enrolled_students, get_today_logs, save_attendance


def show_manual_attendance(subjects):
    st.subheader("Manual Attendance")
    if not subjects:
        return

    options = {f"{s['subject_code']}: {s['name']}": s["subject_id"] for s in subjects}
    subject_id = options[st.selectbox("Choose subject", list(options), key="manual_subject")]
    lecture_no = st.number_input("Lecture number", min_value=1, max_value=10, value=1, key="manual_lecture")

    students = get_enrolled_students(subject_id)
    if not students:
        st.info("No students have joined this subject")
        return

    logs = get_today_logs(subject_id, lecture_no)
    present = set()
    with st.form("manual_form"):
        st.caption("Tick the students who are present")
        for s in students:
            saved = logs.get(s["student_id"])
            if st.checkbox(
                f"{s['name']} (Roll No: {s.get('roll_no') or '-'})",
                value=bool(saved and saved["is_present"]),
                key=f"manual_{subject_id}_{lecture_no}_{s['student_id']}",
            ):
                present.add(s["student_id"])
        submitted = st.form_submit_button("Save Manual Attendance", type="primary")

    if submitted:
        save_attendance(subject_id, students, present, lecture_no, override=True)
        st.success("Attendance saved!")