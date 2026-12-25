from auth import supabase
from face import is_same_face


def find_student_by_face(embedding):
    result = supabase.table("students").select("*").execute()
    for student in result.data:
        if student["face_embedding"] and is_same_face(student["face_embedding"], embedding):
            return student
    return None


def register_student(name, embedding):
    if find_student_by_face(embedding):
        return False
    supabase.table("students").insert(
        {"name": name, "face_embedding": embedding}
    ).execute()
    return True