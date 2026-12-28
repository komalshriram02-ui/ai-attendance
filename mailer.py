import smtplib
from email.message import EmailMessage
import streamlit as st


def send_email(to, subject, body):
    if not to:
        return False
    try:
        message = EmailMessage()
        message["From"] = st.secrets["EMAIL_ADDRESS"]
        message["To"] = to
        message["Subject"] = subject
        message.set_content(body)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=10) as server:
            server.login(st.secrets["EMAIL_ADDRESS"], st.secrets["EMAIL_APP_PASSWORD"])
            server.send_message(message)
        return True
    except Exception as error:
        print("Email failed:", error)
        return False