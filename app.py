import streamlit as st
from config import ADMIN_USERNAME, ADMIN_PASSWORD_HASH, INSTITUTE_NAME
from database import test_connection
from styles import CSS
from utils.helpers import verify_password

st.set_page_config(page_title="Student Management | Northstar",page_icon="🎓",layout="wide",initial_sidebar_state="expanded")
st.markdown(CSS,unsafe_allow_html=True)

def login():
    st.title("Student Management System")
    st.caption(f"Sign in to {INSTITUTE_NAME}")
    if not ADMIN_PASSWORD_HASH:
        st.error("Admin login is not configured. Set ADMIN_PASSWORD_HASH in your .env using the instructions in README.md.")
        st.code("python -c \"from utils.helpers import make_password_hash; print(make_password_hash('your-long-password'))\"")
        st.stop()
    with st.form("login"):
        username=st.text_input("Username",value="admin"); password=st.text_input("Password",type="password")
        if st.form_submit_button("Sign in",type="primary"):
            if username==ADMIN_USERNAME and verify_password(password,ADMIN_PASSWORD_HASH): st.session_state.authenticated=True; st.rerun()
            else: st.error("Invalid username or password.")
    st.stop()

if not st.session_state.get("authenticated"): login()
with st.sidebar:
    st.markdown(f"## 🎓 {INSTITUTE_NAME}")
    st.caption("STUDENT ADMINISTRATION")
    page=st.radio("Navigation",["Dashboard","Students","Courses","Attendance","Examination Marks","Analytics","Settings"],label_visibility="collapsed")
    st.divider()
    st.caption(f"Signed in as **{ADMIN_USERNAME}**")
    if st.button("Sign out",use_container_width=True): st.session_state.clear(); st.rerun()
try:
    if page=="Dashboard":
        from modules.dashboard import show
    elif page=="Students":
        from modules.students import show
    elif page=="Courses":
        from modules.courses import show
    elif page=="Attendance":
        from modules.attendance import show
    elif page=="Examination Marks":
        from modules.marks import show
    elif page=="Analytics":
        from modules.analytics import show
    else:
        def show():
            st.title("Settings")
            st.subheader("Institute"); st.write(INSTITUTE_NAME)
            st.subheader("Database connection")
            ok,info=test_connection()
            if ok: st.success(f"Connected to MySQL {info}")
            else: st.error(f"Database connection failed: {info}")
            st.subheader("Application information"); st.write("Student Management System · Python, MySQL, Streamlit, Pandas and Matplotlib")
            st.caption("Credentials are loaded from local environment variables. Do not share your .env file.")
    show()
except Exception as exc:
    st.error("This page could not load. Check your MySQL service, schema and .env settings.")
    with st.expander("Technical detail"): st.code(str(exc))
