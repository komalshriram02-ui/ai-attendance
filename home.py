import streamlit as st

CSS = """
<style>
.hero{background:linear-gradient(135deg,#0F172A,#1E3A8A,#2563EB);color:#fff;border-radius:24px;
  padding:56px 24px;text-align:center;animation:up .8s ease}
.hero h1{color:#fff;font-size:2.6rem;margin:14px 0}
.hero p{color:#DBEAFE;font-size:1.1rem;margin:0}
.badge{display:inline-block;border:1px solid #93C5FD;border-radius:99px;padding:5px 16px;font-size:.85rem}
.title{text-align:center;font-size:1.7rem;font-weight:700;margin:36px 0 14px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
.card{border:1px solid rgba(59,130,246,.3);background:rgba(59,130,246,.07);border-radius:16px;
  padding:20px;transition:transform .25s,box-shadow .25s;animation:up .8s ease}
.card:hover{transform:translateY(-6px);box-shadow:0 12px 28px rgba(37,99,235,.25)}
.icon{font-size:2rem}
.card b{display:block;margin:8px 0 4px}
.num{width:38px;height:38px;border-radius:50%;background:#2563EB;color:#fff;
  display:flex;align-items:center;justify-content:center;font-weight:700}
.chips{text-align:center}
.chips span{display:inline-block;border:1px solid #3B82F6;border-radius:99px;padding:6px 14px;margin:4px}
.foot{text-align:center;opacity:.7;margin-top:36px;font-size:.85rem}
.st-key-student_card,.st-key-teacher_card{transition:transform .25s;border-radius:16px}
.st-key-student_card:hover,.st-key-teacher_card:hover{transform:translateY(-5px)}
@keyframes up{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style>
"""

FEATURES = [
    ("📸", "Face Attendance", "One classroom photo marks registered students present."),
    ("🔍", "Doubtful Match Review", "The teacher verifies weak face matches before saving."),
    ("🎙️", "Voice Attendance", "Students are identified by their voice."),
    ("👁️", "Blink Check", "Eyes open and closed photos help block printed pictures."),
    ("🔳", "QR Join", "Scan a code to join a subject."),
    ("📚", "Subject Cards", "See students and classes held for every subject."),
    ("🗓️", "Lecture-wise Records", "No duplicate entries, with CSV download."),
    ("📈", "75% Calculator", "Know how many lectures you need or can miss."),
    ("🔔", "Notifications", "In-app and email alerts for data requests."),
    ("🛡️", "Data Control", "Request deletion of face and voice data."),
    ("🔐", "Secure Access", "Hashed passwords and teacher invite code."),
    ("🌗", "Light and Dark", "Choose the theme you like."),
]

STEPS = [
    ("Create", "The teacher creates a subject and shares its QR code."),
    ("Register", "The student registers their face and voice."),
    ("Mark", "The teacher takes attendance by face or voice."),
    ("Track", "Both can see the attendance percentage."),
]


def open_page(page):
    st.session_state.page = page


def portal_card(key, title, text, label, page):
    with st.container(border=True, key=key):
        st.subheader(title)
        st.write(text)
        st.button(label, type="primary", width="stretch", on_click=open_page, args=(page,))


def show_home():
    st.html(CSS)
    st.html(
        '<div class="hero"><span class="badge">✨ Face + Voice Recognition</span>'
        "<h1>🎓 Intelligent AI Attendance</h1>"
        "<p>No more roll calls. Take attendance in a few clicks.</p></div>"
    )

    st.html('<div class="title">Choose your portal</div>')
    left, right = st.columns(2)
    with left:
        portal_card("student_card", "🧑‍🎓 Student", "Log in with your face and track attendance.", "Student Portal", "student")
    with right:
        portal_card("teacher_card", "🧑‍🏫 Teacher", "Manage subjects and take attendance.", "Teacher Portal", "teacher")

    cards = "".join(
        f'<div class="card"><div class="icon">{icon}</div><b>{title}</b>{text}</div>'
        for icon, title, text in FEATURES
    )
    st.html(f'<div class="title">Features</div><div class="grid">{cards}</div>')

    steps = "".join(
        f'<div class="card"><div class="num">{number}</div><b>{title}</b>{text}</div>'
        for number, (title, text) in enumerate(STEPS, start=1)
    )
    st.html(f'<div class="title">How it works</div><div class="grid">{steps}</div>')

    st.html(
        '<div class="title">Privacy first</div><div class="card">🛡️ Face and voice are saved as numbers, '
        "not as photos or recordings, and only with the student's consent.</div>"
    )
    st.html(
        '<div class="title">Built with</div><div class="chips"><span>Python</span><span>Streamlit</span>'
        "<span>Supabase</span><span>dlib</span><span>Resemblyzer</span><span>bcrypt</span>"
        "<span>segno</span><span>Gmail SMTP</span></div>"
        '<div class="foot">Intelligent AI Attendance • Class project</div>'
    )