from auth import supabase


def create_subject(teacher_id, code, name, section):
    existing = supabase.table("subjects").select("subject_id").eq("subject_code", code).execute()
    if existing.data:
        return False
    supabase.table("subjects").insert(
        {"subject_code": code, "name": name, "section": section, "teacher_id": teacher_id}
    ).execute()
    return True


def get_subjects(teacher_id):
    result = supabase.table("subjects").select("*").eq("teacher_id", teacher_id).execute()
    return result.data