import streamlit as st
from pypdf import PdfReader
from llm_analyzer import analyze_resume

st.set_page_config(page_title="AI Resume Analyzer", page_icon="🚀", layout="wide")

# Custom CSS for colorful header, cards, and buttons
st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(90deg, #4F46E5 0%, #7C3AED 50%, #EC4899 100%);
        padding: 1.5rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .main-header h1 {
        color: white;
        margin: 0;
        font-size: 2.2rem;
    }
    .main-header p {
        color: #F3E8FF;
        margin: 0.3rem 0 0 0;
    }
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #4F46E5, #EC4899);
        color: white;
        font-weight: bold;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 2rem;
        width: 100%;
        font-size: 1.1rem;
    }
    div.stButton > button:first-child:hover {
        opacity: 0.9;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# Colorful Banner
st.markdown("""
    <div class="main-header">
        <h1>🚀 AI Resume Analyzer</h1>
        <p>Match your resume against any job description with categorized AI insights</p>
    </div>
""", unsafe_allow_html=True)

# Side-by-side Front Form
col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container(border=True):
        st.subheader("📤 Step 1: Upload Resume")
        uploaded_file = st.file_uploader("Choose your PDF resume", type=["pdf"])
        if uploaded_file:
            st.success(f"Loaded: {uploaded_file.name}")

with col2:
    with st.container(border=True):
        st.subheader("📋 Step 2: Job Description")
        job_desc = st.text_area("Paste the target job description here", height=160, placeholder="Paste role requirements, skills, and responsibilities...")

# Action Button
st.write("")
analyze_clicked = st.button("✨ Analyze Resume Now")

# Results Section
if analyze_clicked:
    if not uploaded_file or not job_desc.strip():
        st.warning("⚠️ Please upload a PDF resume and paste a job description first.")
    else:
        with st.spinner("🔍 Scanning skills, experience, and ATS compatibility..."):
            reader = PdfReader(uploaded_file)
            resume_text = ""
            for page in reader.pages:
                resume_text += page.extract_text() or ""

            report = analyze_resume(resume_text, job_desc)

        st.divider()

        # Score & Summary Banner
        score_col, summary_col = st.columns([1, 2], gap="large")
        with score_col:
            with st.container(border=True):
                st.metric(label="🎯 Overall Match Score", value=f"{report.match_score}%")
                st.progress(report.match_score / 100)
                if report.match_score >= 75:
                    st.success("Strong Match!")
                elif report.match_score >= 50:
                    st.info("Moderate Match — Room to improve")
                else:
                    st.error("Low Match — Needs tailoring")

        with summary_col:
            with st.container(border=True):
                st.subheader("📝 Executive Summary")
                st.write(report.summary)

        # Categorized Tabs
        tab1, tab2, tab3 = st.tabs([
            "✅ Skills Breakdown",
            "💼 Experience & Impact",
            "🎨 Formatting & ATS Tips"
        ])

        with tab1:
            s_col1, s_col2 = st.columns(2, gap="medium")
            with s_col1:
                st.success("### ✅ Matched Skills")
                if report.matched_skills:
                    for skill in report.matched_skills:
                        st.markdown(f"- **{skill}**")
                else:
                    st.write("No direct skill matches detected.")

            with s_col2:
                st.error("### ❌ Missing Skills")
                if report.missing_skills:
                    for skill in report.missing_skills:
                        st.markdown(f"- **{skill}**")
                else:
                    st.write("No major missing skills found!")

        with tab2:
            st.info("### 💡 How to Strengthen Your Experience")
            for tip in report.experience_feedback:
                st.markdown(f"- {tip}")

        with tab3:
            st.warning("### 🛠️ ATS & Formatting Improvements")
            for tip in report.formatting_tips:
                st.markdown(f"- {tip}")
