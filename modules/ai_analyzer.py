from google import genai
import streamlit as st


def generate_ai_feedback(resume_text, job_description):

    api_key = st.secrets["GEMINI_API_KEY"]
    if not api_key:
        return "Gemini API key not found. Check your secrets.toml file."

    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are an expert resume reviewer.

    Analyze the following resume based on the job description.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}

    Provide feedback under these headings:

    1. Resume Strengths
    2. Areas for Improvement
    3. Missing or Relevant Skills
    4. Project Description Improvements
    5. Overall Recommendations

    Give practical, specific and constructive feedback.
    Do not invent qualifications or experience.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
