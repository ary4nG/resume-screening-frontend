import streamlit as st
from utils import upload_resume

st.set_page_config(page_title="Upload Resume", page_icon="📄")

st.title("📄 Upload Resume")

if "token" not in st.session_state or not st.session_state.token:
    st.warning("Please login to upload resumes.")
    st.stop()

uploaded_file = st.file_uploader("Choose a PDF or DOCX file", type=["pdf", "docx"])

if uploaded_file is not None:
    st.info(f"File: {uploaded_file.name}")
    
    if st.button("Analyze Resume"):
        with st.spinner("Analyzing resume..."):
            response = upload_resume(uploaded_file)
            
            if response and response.status_code in [200, 201]:
                data = response.json()
                st.success("Resume uploaded and analyzed successfully!")
                st.session_state.last_resume_id = data.get("resume_id")
                
                st.subheader("Extracted Skills")
                skills = data.get("extracted_skills", [])
                if skills:
                    st.write(", ".join([f"`{skill}`" for skill in skills]))
                else:
                    st.warning("No skills extracted.")
                    
                st.metric("Resume ID", data.get("resume_id"))
            else:
                st.error(f"Failed to upload resume. Status: {response.status_code if response else 'Error'}")
                if response:
                    st.code(response.text)
