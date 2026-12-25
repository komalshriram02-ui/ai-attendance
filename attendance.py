import numpy as np
from auth import supabase


def get_enrolled_students(subject_id):
    result = (
        supabase.table("subject_students")
        .select("students(*)")
        .eq("subject_id", subject_id)
        .execute()
    )
    return [row["students"] for row in result.data]


def find_present_students(students, embeddings, threshold=0.55):
    present_ids = set()
    known = [s for s in students if s["face_embedding"]]
    if not known:
        return present_ids

    for face in embeddings:
        distances = [
            np.linalg.norm(np.array(s["face_embedding"]) - np.array(face)) for s in known
        ]
        best = int(np.argmin(distances))
        if distances[best] < threshold:
            present_ids.add(known[best]["student_id"])
    return present_ids


def save_attendance(subject_id, students, present_ids):
    rows = [
        {
            "subject_id": subject_id,
            "student_id": s["student_id"],
            "is_present": s["student_id"] in present_ids,
        }
        for s in students
    ]
    supabase.table("attendance_logs").insert(rows).execute()