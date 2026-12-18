# Smart ATS Resume Analyzer

A Streamlit app that compares a resume (PDF) against a job description and returns an ATS-style analysis using Google's Gemini model.

## Features

- Upload a resume as a PDF and paste a job description
- Extracts the resume text with `pypdf`
- Sends both to Gemini (`gemini-2.5-flash`) and asks for a structured JSON answer
- Shows:
  - **JD Match** percentage
  - **Missing Keywords**
  - **Strengths** and **Weaknesses**
  - **Profile Summary**
  - **Suggestions** to improve the resume

## Tech stack

Python, Streamlit, Google Gen AI SDK (`google-genai`), pypdf, python-dotenv

## Setup

1. Clone the repository:

```bash
git clone https://github.com/sripadmaja062004/smart-ats-resume-analyzer.git
cd smart-ats-resume-analyzer
```

2. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Get a free API key from [Google AI Studio](https://aistudio.google.com/apikey), then copy `.env.example` to `.env` and add your key:

```
GOOGLE_API_KEY="your_google_api_key_here"
```

5. Run the app:

```bash
streamlit run app.py
```

## Notes

- Your `.env` file is listed in `.gitignore`, so your API key is never uploaded.
- Only text-based PDFs work. Scanned resumes (images) have no text to extract.
- The analysis comes from an AI model, so treat the match score as a guide, not an exact ATS result.
