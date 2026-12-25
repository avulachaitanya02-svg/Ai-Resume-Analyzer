import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

load_dotenv()

client = genai.Client()

class ResumeReport(BaseModel):
    match_score: int = Field(description="Match score from 0 to 100")
    summary: str = Field(description="Brief overall evaluation of the resume against the job description")
    matched_skills: list[str] = Field(description="Key skills from the job description that are clearly present in the resume")
    missing_skills: list[str] = Field(description="Key skills or qualifications from the job description missing in the resume")
    experience_feedback: list[str] = Field(description="Suggestions to improve work experience bullets, impact, and metrics")
    formatting_tips: list[str] = Field(description="Suggestions to improve layout, ATS readability, and keywords")

def analyze_resume(resume_text: str, job_description: str) -> ResumeReport:
    prompt = f"""
    Compare the following resume against the job description.
    Categorize your feedback clearly into matched skills, missing skills, experience improvements, and formatting/ATS tips.

    JOB DESCRIPTION:
    {job_description}

    RESUME:
    {resume_text}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ResumeReport,
        ),
    )

    return response.parsed
