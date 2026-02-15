import streamlit as st
import plotly.graph_objects as go
from utils import match_resume_to_job, predict_shortlist

st.set_page_config(page_title="Match Analysis", page_icon="📊", layout="wide")

st.title("📊 Match Analysis")

if "token" not in st.session_state or not st.session_state.token:
    st.warning("Please login to view analysis.")
    st.stop()

col1, col2 = st.columns(2)

with col1:
    resume_id = st.number_input("Resume ID", min_value=1, value=st.session_state.get("last_resume_id", 1))
with col2:
    job_id = st.number_input("Job ID", min_value=1, value=st.session_state.get("last_job_id", 1))

if st.button("Running Matching Analysis", type="primary"):
    with st.spinner("Crunching numbers..."):
        # Get Match Data
        match_res = match_resume_to_job(resume_id, job_id)
        
        if match_res and match_res.status_code == 200:
            match_data = match_res.json()
            
            # Get Prediction Data
            pred_res = predict_shortlist(resume_id, job_id)
            pred_data = {}
            if pred_res and pred_res.status_code == 200:
                pred_data = pred_res.json()
            
            # --- Visualizations ---
            
            # Top Metrics
            m1, m2, m3 = st.columns(3)
            m1.metric("Match Score", f"{match_data['match_score']*100:.1f}%")
            m2.metric("Shortlist Prob.", f"{pred_data.get('shortlist_probability', 0)*100:.1f}%")
            m3.metric("Risk Level", pred_data.get('risk_level', 'N/A'))
            
            # Gauge Chart for Match Score
            fig = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = match_data['match_score'] * 100,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Match Score"},
                gauge = {
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 50], 'color': "lightgray"},
                        {'range': [50, 80], 'color': "gray"},
                        {'range': [80, 100], 'color': "lightgreen"}],
                }
            ))
            st.plotly_chart(fig, use_container_width=True)
            
            # Skills Analysis
            st.divider()
            c1, c2 = st.columns(2)
            
            with c1:
                st.subheader("✅ Matched Skills")
                matched = match_data.get('matched_skills', [])
                if matched:
                    st.success(", ".join(matched))
                else:
                    st.write("No matching skills found.")
            
            with c2:
                st.subheader("❌ Missing Skills")
                missing = match_data.get('missing_skills', [])
                if missing:
                    st.error(", ".join(missing))
                else:
                    st.write("No missing skills!")
            
            # Recommendations
            st.divider()
            st.subheader("💡 Recommendations")
            recs = match_data.get('recommendations', [])
            if recs:
                for rec in recs:
                    st.info(rec)
            else:
                st.write("No specific recommendations.")
                
        else:
            st.error("Failed to fetch match results. Please check IDs.")
