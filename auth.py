import bcrypt
import streamlit as st
from supabase import create_client

supabase = create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])


def find_teacher(username):
    result = supabase.table("teachers").select("*").eq("username", username).execute()
    return result.data[0] if result.data else None


def register_teacher(name, username, password, email=None):
    if find_teacher(username):
        return False
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    supabase.table("teachers").insert(
        {"name": name, "username": username, "password_hash": hashed, "email": email or None}
    ).execute()
    return True


def login_teacher(username, password):
    teacher = find_teacher(username)
    if teacher and bcrypt.checkpw(password.encode(), teacher["password_hash"].encode()):
        return teacher
    return None


def is_valid_invite(code):
    expected = st.secrets.get("TEACHER_INVITE_CODE", "")
    return bool(expected) and code.strip() == expected