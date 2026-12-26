\# Intelligent AI Attendance



\*\*Live Demo:\*\* https://komal02-ai-attendance.streamlit.app/





An attendance system that uses face and voice recognition.

Built as a class project, following Shradha Khapra's course.



\## Features

\- Teacher registration and login (hashed passwords)

\- Create subjects

\- Student face registration and face login

\- Students join subjects using a subject code

\- Student voice registration

\- Face attendance and voice attendance

\- Attendance records with CSV download



\## Tech Stack

Python, Streamlit, Supabase (PostgreSQL), dlib, Resemblyzer, bcrypt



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

```



8\. `streamlit run app.py`



\## Limitations

\- A photo or voice recording could be used to fool the system

\- Recognition accuracy depends on lighting and background noise

