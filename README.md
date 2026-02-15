# Resume Screening AI - Frontend

A Streamlit dashboard for the Resume Screening API.

## 🚀 Features
- **Login/Register**: Secure authentication with the backend.
- **Upload Resume**: Parse PDF/DOCX resumes and extract skills.
- **Post Jobs**: Create job descriptions with required skills.
- **Match Analysis**: Visual dashboard for resume-job matching and gap analysis.

## 🛠 Setup

1.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the app**:
    ```bash
    streamlit run app.py
    ```

3.  **Environment Variables**:
    Create a `.env` file (optional, defaults to localhost):
    ```ini
    API_URL=http://localhost:8000
    ```
