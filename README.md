# Intelligent AI Attendance

**Live Demo:** https://komal02-ai-attendance.streamlit.app

An attendance system that uses face and voice recognition.
Built as a class project, following Shradha Khapra's course, and extended with extra features.

## Features
- Teacher registration with an invite code and hashed passwords
- Teacher dashboard with subject cards and QR code sharing
- Student face registration with roll number
- Face login with a blink-based liveness check
- Face attendance with manual review of doubtful matches
- Voice attendance
- Lecture-wise records, duplicate prevention and CSV download
- Attendance percentage, below-75% alert and recovery calculator
- Data deletion requests with teacher approval
- In-app and email notifications
- Landing page, light and dark theme

## Tech Stack
Python, Streamlit, Supabase (PostgreSQL), dlib, Resemblyzer, bcrypt, segno, Gmail SMTP

## Setup (Windows, Python 3.11)
1. Clone the repository and open the folder
2. `py -3.11 -m venv venv`
3. `venv\Scripts\activate`
4. `pip install -r requirements.txt`
5. `pip install resemblyzer==0.1.4 --no-deps`
6. Create the tables in Supabase using `schema.sql`
7. Add `.streamlit/secrets.toml`:

```toml
SUPABASE_URL = "your-project-url"
SUPABASE_KEY = "your-secret-key"
TEACHER_INVITE_CODE = "your-invite-code"
EMAIL_ADDRESS = "your-email"
EMAIL_APP_PASSWORD = "your-app-password"
```

8. `streamlit run app.py`

## Limitations
- The blink check is basic: a video or two different photos could still fool it
- Classroom face attendance and voice attendance have no liveness check
- Email addresses are not verified
- Recognition accuracy depends on lighting and background noise