from datetime import datetime, timedelta, timezone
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


def find_matches(students, embeddings, sure=0.50, doubt=0.60):
    present_ids = set()
    doubtful_ids = set()
    known = [s for s in students if s["face_embedding"]]
    if not known:
        return present_ids, doubtful_ids

    for face in embeddings:
        distances = [
            np.linalg.norm(np.array(s["face_embedding"]) - np.array(face)) for s in known
        ]
        best = int(np.argmin(distances))
        if distances[best] < sure:
            present_ids.add(known[best]["student_id"])
        elif distances[best] < doubt:
            doubtful_ids.add(known[best]["student_id"])
    return present_ids, doubtful_ids - present_ids


def find_present_students(students, embeddings, threshold=0.55):
    present_ids, _ = find_matches(students, embeddings, threshold, threshold)
    return present_ids


def save_attendance(subject_id, students, present_ids, lecture_no=1):
    ist = timezone(timedelta(hours=5, minutes=30))
    today = datetime.now(ist).replace(hour=0, minute=0, second=0, microsecond=0)

    existing = (
        supabase.table("attendance_logs")
        .select("log_id, student_id, is_present")
        .eq("subject_id", subject_id)
        .eq("lecture_no", lecture_no)
        .gte("marked_at", today.isoformat())
        .execute()
        .data
    )
    logs = {row["student_id"]: row for row in existing}

    new_rows = []
    for s in students:
        student_id = s["student_id"]
        present = student_id in present_ids
        if student_id not in logs:
            new_rows.append(
                {
                    "subject_id": subject_id,
                    "student_id": student_id,
                    "is_present": present,
                    "lecture_no": lecture_no,
                }
            )
        elif present and not logs[student_id]["is_present"]:
            supabase.table("attendance_logs").update({"is_present": True}).eq(
                "log_id", logs[student_id]["log_id"]
            ).execute()

    if new_rows:
        supabase.table("attendance_logs").insert(new_rows).execute()