import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
API_URL = os.getenv("API_URL", "http://localhost:8000")

# Page Configuration
st.set_page_config(
    page_title="Resume Screener AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session State
if "token" not in st.session_state:
    st.session_state.token = None
if "user" not in st.session_state:
    st.session_state.user = None

def main():
    st.title("🤖 AI Resume Screening System")
    
    st.markdown("""
    Welcome to the **AI-Powered Resume Screening System**. This dashboard allows you to:
    
    1.  **Analyze Resumes**: extracting skills automatically using NLP.
    2.  **Manage Jobs**: Create job descriptions with required skills.
    3.  **Match Candidates**: Get AI-driven match scores and gap analysis.
    """)
    
    # Sidebar Navigation
    st.sidebar.title("Navigation")
    
    if st.session_state.token:
        st.sidebar.success(f"Logged in as: {st.session_state.user['email']}")
        if st.sidebar.button("Logout"):
            st.session_state.token = None
            st.session_state.user = None
            st.rerun()
        
        page = st.sidebar.radio("Go to", ["Dashboard", "Upload Resume", "Post Job", "Match Analyzer"])
    else:
        st.sidebar.warning("Please login to access features")
        page = "Login"

    # Routing
    if page == "Login":
        render_login()
    elif page == "Dashboard":
        st.write("Dashboard coming soon...")
    elif page == "Upload Resume":
        st.write("Resume Upload coming soon...")
    
def render_login():
    st.header("Login")
    
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        with st.form("login_form"):
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")
            
            if submitted:
                try:
                    res = requests.post(f"{API_URL}/login", json={"email": email, "password": password})
                    if res.status_code == 200:
                        data = res.json()
                        st.session_state.token = data["access_token"]
                        st.session_state.user = {"email": email} # In real app, decode token to get user info
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error(f"Login failed: {res.text}")
                except Exception as e:
                    st.error(f"Connection error: {e}")

    with tab2:
        with st.form("register_form"):
            new_email = st.text_input("Email")
            new_password = st.text_input("Password", type="password")
            role = st.selectbox("Role", ["student", "recruiter"])
            submitted = st.form_submit_button("Register")
            
            if submitted:
                try:
                    res = requests.post(f"{API_URL}/register", json={
                        "email": new_email, 
                        "password": new_password,
                        "role": role
                    })
                    if res.status_code == 201:
                        st.success("Registration successful! Please login.")
                    else:
                        st.error(f"Registration failed: {res.text}")
                except Exception as e:
                    st.error(f"Connection error: {e}")

if __name__ == "__main__":
    main()
