import streamlit as st
from auth import login_teacher

ENTER_JS = """
<script>
if (!window.enterToPassword) {
  window.enterToPassword = true;
  document.addEventListener("keydown", function (event) {
    if (event.key !== "Enter" || event.target.getAttribute("aria-label") !== "Username") return;
    const form = event.target.closest('[data-testid="stForm"]');
    if (!form) return;
    event.preventDefault();
    event.stopPropagation();
    form.querySelector('input[aria-label="Password"]').focus();
  }, true);
}
</script>
"""


def show_login_form():
    with st.form("teacher_login"):
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", max_chars=64, key="login_pass")
        submitted = st.form_submit_button("Login", type="primary")

    st.html(ENTER_JS, unsafe_allow_javascript=True)

    if submitted:
        teacher = login_teacher(username.strip(), password)
        if teacher:
            st.session_state.teacher = teacher
            st.rerun()
        else:
            st.error("Invalid username or password")