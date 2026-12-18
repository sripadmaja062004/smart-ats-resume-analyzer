import os
import json
import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader
from google import genai

# Load environment variables
load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))


def get_gemini_response(prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text


def extract_pdf_text(uploaded_file):
    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"

    return text


PROMPT = """
You are an expert ATS (Applicant Tracking System).

You have extensive experience recruiting for:

- Data Science
- Machine Learning
- Deep Learning
- Generative AI
- LLM Engineering
- NLP
- Software Engineering
- Backend Development
- Cloud
- Big Data

Compare the Resume with the Job Description.

Return ONLY valid JSON.

Resume:
{resume}

Job Description:
{jd}

Return:

{{
    "JD Match": "0-100%",
    "Missing Keywords": [],
    "Strengths": [],
    "Weaknesses": [],
    "Profile Summary": "",
    "Suggestions": []
}}
"""


st.set_page_config(page_title="Smart ATS", page_icon="📄")

st.title("📄 Smart ATS Resume Analyzer")

jd = st.text_area(
    "Paste Job Description",
    height=250
)

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

if st.button("Analyze Resume"):

    if uploaded_file is None:
        st.error("Please upload a resume.")
        st.stop()

    if jd.strip() == "":
        st.error("Please paste the Job Description.")
        st.stop()

    with st.spinner("Analyzing Resume..."):

        resume_text = extract_pdf_text(uploaded_file)

        prompt = PROMPT.format(
            resume=resume_text,
            jd=jd
        )

        result = get_gemini_response(prompt)

    st.success("Analysis Completed")

    try:
        parsed = json.loads(result)

        st.metric("ATS Match", parsed["JD Match"])

        st.subheader("Missing Keywords")
        st.write(parsed["Missing Keywords"])

        st.subheader("Strengths")
        st.write(parsed["Strengths"])

        st.subheader("Weaknesses")
        st.write(parsed["Weaknesses"])

        st.subheader("Profile Summary")
        st.write(parsed["Profile Summary"])

        st.subheader("Suggestions")
        st.write(parsed["Suggestions"])

    except Exception:
        st.write(result)