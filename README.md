# AI Resume Analyzer

A web app that compares a resume with a job description, finds missing skills and suggests improvements using an LLM (Google Gemini).

## Features
- Upload a resume in PDF format
- Paste any job description
- Match score (0–100) and summary
- Matched and missing skills
- Experience and ATS formatting tips

## Tech Stack
Python, Streamlit, pypdf, Google GenAI SDK, Pydantic, python-dotenv

## Project Structure
- `app.py`: user interface
- `llm_analyzer.py`: Gemini analysis

## Setup
```bash
git clone https://github.com/avulachaitanya02-svg/Ai-Resume-Analyzer.git
cd Ai-Resume-Analyzer
python -m venv venv
venv\Scripts\activate
pip install streamlit pypdf google-genai pydantic python-dotenv
```

Create a `.env` file:
```
GEMINI_API_KEY=your_api_key_here
```

Run the app:
```bash
streamlit run app.py
```

## Limitations
- Scanned (image-only) PDFs are not supported
- Scores are AI estimates, not real ATS results

## Author
Avula Chaitanya
