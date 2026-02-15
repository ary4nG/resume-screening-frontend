import requests
import streamlit as st
import os

API_URL = os.getenv("API_URL", "http://localhost:8000")

def get_headers():
    """Get authorization headers with token."""
    if "token" not in st.session_state or not st.session_state.token:
        return {}
    return {"Authorization": f"Bearer {st.session_state.token}"}

def upload_resume(file):
    """Upload a resume file to the API."""
    files = {"file": (file.name, file, file.type)}
    try:
        response = requests.post(f"{API_URL}/upload-resume", headers=get_headers(), files=files)
        return response
    except Exception as e:
        st.error(f"Error uploading resume: {e}")
        return None

def post_job(title, description):
    """Create a new job posting."""
    payload = {"title": title, "description": description}
    try:
        response = requests.post(f"{API_URL}/upload-job", headers=get_headers(), json=payload)
        return response
    except Exception as e:
        st.error(f"Error posting job: {e}")
        return None

def match_resume_to_job(resume_id, job_id):
    """Match a resume to a job."""
    payload = {"resume_id": resume_id, "job_id": job_id}
    try:
        response = requests.post(f"{API_URL}/match", headers=get_headers(), json=payload)
        return response
    except Exception as e:
        st.error(f"Error matching resume: {e}")
        return None

def predict_shortlist(resume_id, job_id):
    """Get shortlist prediction."""
    try:
        response = requests.get(f"{API_URL}/predict-shortlist/{resume_id}/{job_id}", headers=get_headers())
        return response
    except Exception as e:
        st.error(f"Error preventing shortlist: {e}")
        return None
