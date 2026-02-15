import streamlit as st
from utils import post_job

st.set_page_config(page_title="Post Job", page_icon="💼")

st.title("💼 Post Job Description")

if "token" not in st.session_state or not st.session_state.token:
    st.warning("Please login to post jobs.")
    st.stop()

with st.form("job_form"):
    title = st.text_input("Job Title", placeholder="e.g. Senior Python Developer")
    description = st.text_area("Job Description", height=200, placeholder="Paste the job requirements here...")
    
    submitted = st.form_submit_button("Create Job")
    
    if submitted:
        if not title or not description:
            st.error("Please fill in all fields.")
        else:
            with st.spinner("Creating job..."):
                response = post_job(title, description)
                
                if response and response.status_code in [200, 201]:
                    data = response.json()
                    st.success("Job posted successfully!")
                    st.session_state.last_job_id = data.get("job_id")
                    
                    st.subheader("Required Skills Extracted")
                    skills = data.get("required_skills", [])
                    if skills:
                        st.write(", ".join([f"`{skill}`" for skill in skills]))
                    
                    st.metric("Job ID", data.get("job_id"))
                else:
                    st.error(f"Failed to post job. Status: {response.status_code if response else 'Error'}")
