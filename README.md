\# Intelligent AI Attendance



\*\*Live Demo:\*\* https://komal02-ai-attendance.streamlit.app



An attendance system that uses face and voice recognition.

Built as a class project, following Shradha Khapra's course.



\## Features

\- Teacher registration with an invite code, and login with hashed passwords

\- Create subjects and share them with a QR code

\- Student face registration with roll number

\- Face login with a blink-based liveness check

\- Student voice registration

\- Face attendance and voice attendance, lecture-wise

\- Duplicate attendance prevention

\- Attendance records with CSV download

\- Attendance percentage for students and teachers, with a below-75% alert

\- Light and dark theme



\## Tech Stack

Python, Streamlit, Supabase (PostgreSQL), dlib, Resemblyzer, bcrypt, segno



\## Setup (Windows, Python 3.11)

1\. Clone the repository and open the folder

2\. `py -3.11 -m venv venv`

3\. `venv\\Scripts\\activate`

4\. `pip install -r requirements.txt`

5\. `pip install resemblyzer==0.1.4 --no-deps`

6\. Create the tables in Supabase using `schema.sql`

7\. Add `.streamlit/secrets.toml`:



```toml

SUPABASE\_URL = "your-project-url"

SUPABASE\_KEY = "your-secret-key"

TEACHER\_INVITE\_CODE = "your-invite-code"

```



8\. `streamlit run app.py`



\## Limitations

\- The blink check is basic: a video or two different photos could still fool it

\- Classroom face attendance and voice attendance have no liveness check

\- Recognition accuracy depends on lighting and background noise

