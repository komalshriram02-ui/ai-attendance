from auth import supabase


def join_subject(student_id, code):
    subject = supabase.table("subjects").select("subject_id").eq("subject_code", code).execute()
    if not subject.data:
        return "not_found"

    subject_id = subject.data[0]["subject_id"]
    existing = (
        supabase.table("subject_students")
        .select("*")
        .eq("subject_id", subject_id)
        .eq("student_id", student_id)
        .execute()
    )
    if existing.data:
        return "already"

    supabase.table("subject_students").insert(
        {"subject_id": subject_id, "student_id": student_id}
    ).execute()
    return "joined"


def get_student_subjects(student_id):
    result = (
        supabase.table("subject_students")
        .select("subjects(*)")
        .eq("student_id", student_id)
        .execute()
    )
    return [row["subjects"] for row in result.data]