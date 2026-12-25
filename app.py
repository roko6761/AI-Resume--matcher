import re
from collections import Counter
from datetime import datetime
import streamlit as st

st.set_page_config(page_title="Resume & Job Matcher", page_icon="📄", layout="wide")

SKILLS = [
    "python", "sql", "excel", "power bi", "tableau", "machine learning",
    "deep learning", "natural language processing", "nlp", "pandas", "numpy",
    "scikit-learn", "tensorflow", "pytorch", "streamlit", "flask", "django",
    "fastapi", "rest api", "api testing", "selenium", "html", "css",
    "javascript", "git", "github", "docker", "aws", "azure", "gcp",
    "n8n", "make.com", "workflow automation", "crm", "prompt engineering",
    "generative ai", "llm", "rag", "langchain", "communication",
    "problem solving", "customer support", "troubleshooting", "networking",
    "linux", "windows", "active directory", "help desk", "it support"
]

def normalize(text):
    return re.sub(r"\s+", " ", text.lower()).strip()

def find_skills(text):
    normalized = normalize(text)
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(set(found))

st.title("📄 Resume & Job Description Matcher")
st.caption("A simple rule-based tool that compares skills mentioned in your resume with a job description.")

with st.sidebar:
    st.header("About this project")
    st.write("This app uses a curated skills list and text matching. It does not use an AI model or make hiring decisions.")
    st.write("Use the results as a checklist, not as a measure of your actual suitability.")

left, right = st.columns(2)
with left:
    st.subheader("Your resume")
    resume = st.text_area("Paste resume text", height=300, placeholder="Paste your resume text here...")
with right:
    st.subheader("Job description")
    job = st.text_area("Paste job description", height=300, placeholder="Paste the job description here...")

if st.button("Analyze match", type="primary", use_container_width=True):
    if not resume.strip() or not job.strip():
        st.warning("Please enter both your resume and the job description.")
    else:
        resume_skills = set(find_skills(resume))
        job_skills = set(find_skills(job))
        matched = sorted(resume_skills & job_skills)
        missing = sorted(job_skills - resume_skills)
        score = round((len(matched) / len(job_skills)) * 100) if job_skills else 0

        st.divider()
        st.subheader("Your results")
        c1, c2, c3 = st.columns(3)
        c1.metric("Keyword match", f"{score}%")
        c2.metric("Matched skills", len(matched))
        c3.metric("Skills to review", len(missing))

        st.progress(score / 100)
        a, b = st.columns(2)
        with a:
            st.markdown("#### ✅ Matching skills")
            if matched:
                st.write(", ".join(matched))
            else:
                st.info("No matching skills found from the built-in list.")
        with b:
            st.markdown("#### 📌 Skills in job description not found in resume")
            if missing:
                st.write(", ".join(missing))
            else:
                st.success("All detected job-description skills also appear in the resume.")

        st.markdown("#### 💡 Suggestions")
        if missing:
            st.write("Review the missing skills. Add them to your resume only if you genuinely have that experience.")
        else:
            st.write("Review the job requirements and make sure your resume includes clear examples of your work.")
        st.caption("The percentage is a keyword-overlap score, not an ATS score or probability of getting an interview.")

        report = f"""RESUME & JOB DESCRIPTION MATCH REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}

Keyword match: {score}%
Matched skills: {', '.join(matched) if matched else 'None'}
Skills to review: {', '.join(missing) if missing else 'None'}

Note: This is a basic keyword-overlap result, not an ATS score or hiring prediction.
"""
        st.download_button("Download report", report, file_name="resume_match_report.txt")
