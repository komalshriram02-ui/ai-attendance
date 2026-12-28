from auth import supabase
from face import is_same_face


def find_student_by_face(embedding):
    result = supabase.table("students").select("*").execute()
    for student in result.data:
        if student["face_embedding"] and is_same_face(student["face_embedding"], embedding):
            return student
    return None


def get_student_by_roll(roll_no):
    result = supabase.table("students").select("*").eq("roll_no", roll_no).execute()
    return result.data[0] if result.data else None


def is_roll_taken(roll_no, name):
    student = get_student_by_roll(roll_no)
    if not student:
        return False
    if student["face_embedding"]:
        return True
    return student["name"].strip().lower() != name.lower()


def register_student(name, embedding, roll_no, email=None):
    if find_student_by_face(embedding):
        return False

    data = {"face_embedding": embedding}
    if email:
        data["email"] = email

    old = get_student_by_roll(roll_no)
    if old:
        supabase.table("students").update(data).eq("student_id", old["student_id"]).execute()
    else:
        data["name"] = name
        data["roll_no"] = roll_no
        supabase.table("students").insert(data).execute()
    return True