import io
import segno
import streamlit as st

APP_URL = "https://komal02-ai-attendance.streamlit.app"

def show_qr(subjects):
    st.subheader("Share Subject with QR Code")
    if not subjects:
        return

    options = {f"{s['subject_code']}: {s['name']}": s["subject_code"] for s in subjects}
    code = options[st.selectbox("Choose subject", list(options), key="qr_subject")]
    link = f"{APP_URL}/?code={code}"

    image = io.BytesIO()
    segno.make(link).save(image, kind="png", scale=8, border=4)

    st.image(image.getvalue(), width=250)
    st.code(link)