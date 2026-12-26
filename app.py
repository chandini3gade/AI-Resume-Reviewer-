

import streamlit as st
import pandas as pd

from modules.text_cleaner import clean_text
from modules.contact_extractor import extract_email, extract_phone
from modules.skill_extractor import extract_skills
from modules.job_matcher import compare_skills, calculate_match_percentage
from modules.resume_parser import extract_text_from_pdf
from modules.text_matcher import calculate_text_similarity
from modules.suggestions import generate_suggestions
from modules.section_extractor import detect_sections
from modules.completeness_checker import calculate_completeness
from modules.quality_analyzer import analyze_action_verbs, detect_weak_words
from modules.overall_scorer import calculate_overall_score
from modules.ai_analyzer import generate_ai_feedback



# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Resume Reviewer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar
st.sidebar.title("📄 Resume Reviewer")
st.sidebar.write("Navigate through the application")
def go_to_resume_analysis():
    st.session_state.page_navigation = "Resume Analysis"

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Resume Analysis",
        "About Project"
    ],
    key="page_navigation"

)

st.sidebar.divider()
st.sidebar.info(
    "Upload your resume and compare it "
    "with a job description."
)

if page == "Home":
    st.title("📄 AI Resume Reviewer")
    st.subheader("Welcome to Your Resume Improvement Assistant!")

    st.write(
        "Analyze your resume, compare it with job descriptions, "
        "identify missing skills and discover ways to improve "
        "your job readiness."
    )

    st.divider()

    st.subheader("✨ What Can You Do Here?")
    st.write("🔹 Extract information from your PDF resume.")
    st.write("🔹 Identify your technical skills.")
    st.write("🔹 Compare your resume with job descriptions.")
    st.write("🔹 Calculate resume match and completeness scores.")
    st.write("🔹 Get suggestions to improve your resume.")

    st.divider()
    st.info(
        "💡 Tip: Upload a clear, text-based PDF resume "
        "to get the best analysis results."
    )
    
    st.divider()
    st.button(
        "🚀 Start Resume Analysis",
        on_click=go_to_resume_analysis,
        use_container_width=True
    )

elif page == "Resume Analysis":
    st.title("📊 Resume Analysis")
    st.write("Upload and analyze your resume in PDF format to analyze your skills, "
              "resume completeness, writing quality and job compatibility.")
    st.divider()

elif page == "About Project":
    st.title("ℹ️ About AI Resume Reviewer")
    st.write(
        "AI Resume Reviewer is a Python-based project "
        "designed to help students and job seekers improve "
        "their resumes."
    )

    st.divider()

    st.subheader("🛠️ Technologies Used")
    st.write("🔹 Python – Core programming language")
    st.write("🔹 Streamlit – User interface")
    st.write("🔹 PDFPlumber – PDF text extraction")
    st.write("🔹 Scikit-learn – TF-IDF text similarity")
    st.write("🔹 Regular Expressions – Skill and contact extraction")

    st.divider()
    st.subheader("🎯 Project Objectives")
    st.write("🔹 Analyze resume content.")
    st.write("🔹 Identify technical skills.")
    st.write("🔹 Compare resumes with job descriptions.")
    st.write("🔹 Identify missing sections and weak expressions.")
    st.write("🔹 Provide actionable improvement suggestions.")

    st.caption(
        "Note: This project uses rule-based analysis and "
        "text similarity. It does not provide an official ATS score."
    )




# INITIALIZE SESSION STATE
if "cleaned_text" not in st.session_state:
    st.session_state.cleaned_text = ""

if "skills" not in st.session_state:
    st.session_state.skills = []

if "sections" not in st.session_state:
    st.session_state.sections = []

if "completeness_score" not in st.session_state:
    st.session_state.completeness_score = 0

if "found_sections" not in st.session_state:
    st.session_state.found_sections = []

if "missing_sections" not in st.session_state:
    st.session_state.missing_sections = []

if "action_verbs" not in st.session_state:
    st.session_state.action_verbs = []

if "weak_words" not in st.session_state:
    st.session_state.weak_words = []

if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = None


# RESUME UPLOAD
if page == "Resume Analysis":
    st.subheader("1. Upload Your Resume")

    uploaded_file = st.file_uploader(
        "Upload PDF Resume",
        type=["pdf"]
    )



    # EXTRACT RESUME INFORMATION
    if st.button("Extract Resume Text"):

        if uploaded_file is None:
            st.warning("Please upload a PDF first!")

        else:

            extracted_text = extract_text_from_pdf(uploaded_file)

            if extracted_text and extracted_text.strip():

                cleaned_text = clean_text(extracted_text)

                st.session_state.cleaned_text = cleaned_text
                st.session_state.skills = extract_skills(cleaned_text)
                st.session_state.analysis_results = None
                st.session_state.sections = detect_sections(cleaned_text)

                # Analyze resume writing quality
                action_verbs = analyze_action_verbs(cleaned_text)
                weak_words = detect_weak_words(cleaned_text)

                st.session_state.action_verbs = action_verbs
                st.session_state.weak_words = weak_words

                completeness_score, found_sections, missing_sections = calculate_completeness(
                    st.session_state.sections
                )
                st.session_state.completeness_score = completeness_score
                st.session_state.found_sections = found_sections
                st.session_state.missing_sections = missing_sections

                # Clear old analysis when a new resume is extracted
                st.session_state.analysis_results = None

                st.success("Resume extracted successfully!")

            else:
                st.error("Could not extract text from this PDF."
                        "It may be empty or scanned."
                    )
                st.info("If your PDF is scanned, try uploading a text-based PDF. "
                        "You can also use OCR (Optical Character Recognition) "
                        "to extract text from scanned documents."
                    )


    # DISPLAY RESUME INFORMATION
    if st.session_state.cleaned_text:

        cleaned_text = st.session_state.cleaned_text
        skills = st.session_state.skills

        st.divider()

        st.subheader("2. Resume Information")

        with st.expander("View Extracted Resume Text"):
            st.text_area(
                "Cleaned Resume Content",
                cleaned_text,
                height=250
            )

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Email Address**")
            st.write(extract_email(cleaned_text))

        with col2:
            st.write("**Phone Number**")
            st.write(extract_phone(cleaned_text))

        st.subheader("Technical Skills")

        if skills:
            st.write(", ".join(skills))
        else:
            st.warning("No matching technical skills found.")

        # RESUME SECTIONS
        st.subheader("Resume Sections")
    
        if st.session_state.sections:
            for section in st.session_state.sections:
                st.write(".", section)
        else:
            st.warning("No common resume sections detected.")

        #RESUME COMPLETENESS SCORE
        st.subheader("Resume Completeness Score")
        st.metric(
            "Completeness",
            f"{st.session_state.completeness_score}%"
        )

        st.progress(st.session_state.completeness_score / 100)
        col1, col2 = st.columns(2)

        with col1:
            st.write("✅ Found Sections")
            for section in st.session_state.found_sections:
                st.write("•", section)

        with col2:
            st.write("⚠️ Missing Sections")
            for section in st.session_state.missing_sections:
                st.write("•", section)


        st.subheader("Resume Writing Quality")
        col1, col2 = st.columns(2)

        with col1:
            st.write("✅ Strong Action Verbs")
            if st.session_state.action_verbs:
                st.write(", ".join(st.session_state.action_verbs))
            else:
                st.warning("No strong action verbs detected.")

        with col2:
            st.write("⚠️ Weak Words")

            if st.session_state.weak_words:
                st.write(", ".join(st.session_state.weak_words))
            else:
                st.success("No weak expressions detected!")


        
        # JOB DESCRIPTION
        st.divider()

        st.subheader("3. Job Description")

        job_description = st.text_area(
            "Paste the job description here",
            height=200,
            key="job_description"
        )


        # COMPARE RESUME WITH JOB
        if st.button("Compare Resume with Job"):

            if not job_description.strip():
                st.warning("Please enter a job description.")

            else:

                job_skills = extract_skills(job_description)

                matched, missing = compare_skills(
                    skills,
                    job_skills
                )

                match_percentage = calculate_match_percentage(
                    matched,
                    job_skills
                )

                text_similarity = calculate_text_similarity(
                    cleaned_text,
                    job_description
                )

                overall_score = calculate_overall_score(
                    match_percentage,
                    text_similarity,
                    st.session_state.completeness_score
                )

                suggestions = generate_suggestions(
                    matched,
                    missing
                )

                # Save results to session state
                st.session_state.analysis_results = {
                    "matched": matched,
                    "missing": missing,
                    "match_percentage": match_percentage,
                    "text_similarity": text_similarity,
                    "overall_score": overall_score,
                    "suggestions": suggestions
                }


        # DASHBOARD
        results = st.session_state.analysis_results

        if results:

            matched = results["matched"]
            missing = results["missing"]
            match_percentage = results["match_percentage"]
            text_similarity = results["text_similarity"]
            suggestions = results["suggestions"]

            st.divider()

            st.title("📊 Resume Analysis Dashboard")

            st.subheader("Overall Resume Match Score")
            st.metric(
                "Overall Score",
                f"{st.session_state.analysis_results['overall_score']}%"
            )

            st.progress(
                st.session_state.analysis_results["overall_score"] / 100
            )

            # Score cards
            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Skill Match Score",
                    f"{match_percentage}%"
                )

                st.progress(match_percentage / 100)

            with col2:
                st.metric(
                    "Text Similarity",
                    f"{text_similarity}%"
                )

                st.progress(text_similarity / 100)

            # SKILL COMPARISON
            st.divider()

            st.subheader("Technical Skills Analysis")
            col3, col4 = st.columns(2)

            with col3:

                st.write("✅ Matched Skills")

                if matched:
                    for skill in matched:
                        st.write(f"• {skill}")
                else:
                    st.write("No matching skills found.")

            with col4:

                st.write("⚠️ Missing Skills")

                if missing:
                    for skill in missing:
                        st.write(f"• {skill}")
                else:
                    st.write("No missing skills detected.")


            # SKILLS COMPARISON CHART
            st.divider()

            st.subheader("Skills Comparison")

            chart_data = pd.DataFrame({
                "Skill Status": ["Matched", "Missing"],
                "Number of Skills": [len(matched), len(missing)]
            })

            st.bar_chart(
                chart_data,
                x="Skill Status",
                y="Number of Skills"
            )


            # IMPROVEMENT SUGGESTIONS
            st.divider()

            st.subheader("💡 Resume Improvement Suggestions")
            for suggestion in suggestions:
                st.info(suggestion)

            st.divider()

            st.subheader("AI-Powered Resume Review")
            st.info(
                "Your resume text and job description will be sent to "
                "Google Gemini API to generate AI feedback. "
                "Proceed only if you agree to this."
            )
            agree_to_ai = st.checkbox(
                "I agree to send my resume and job description to Google Gemini for analysis."
            )

            if st.button("Generate AI Feedback", disabled=not agree_to_ai):
                with st.spinner("Gemini is analyzing your resume..."):
                    try:
                        ai_feedback = generate_ai_feedback(
                            cleaned_text,
                            job_description
                        )
                        st.subheader("AI Resume Feedback")
                        st.markdown(ai_feedback)

                    except Exception as e:
                        st.error(f"AI analysis failed: {e}")

            st.caption(
                "Note: These scores are heuristic indicators, "
                "not official ATS scores or guarantees of job suitability."
            )

    else:

        st.info("Upload your resume and click Extract Resume Text to get started.")

