# 🔥 ResumeRoast AI

> **Your resume. The recruiter has no mercy.**

ResumeRoast AI is an AI-powered resume analysis application built with **Streamlit and Google Gemini**. It evaluates a candidate's resume against a target job description and provides recruiter-style feedback, ATS scoring, keyword analysis, skill gaps, bullet-point improvements, and an actionable improvement plan.

---

## 🚀 Features

### 📄 Resume Analysis
- Upload a resume in PDF, DOCX, or TXT format.
- Extract and analyze resume content.
- Compare the resume against a target job description.

### 📊 Recruiter Dashboard
The application generates:
- ATS Score
- Keyword Match Percentage
- Skill Gap Count
- Missing Keywords
- ATS Score Breakdown
- Resume Section Analysis

### 🔑 Keyword Analysis
Identifies:
- Matched technical keywords
- Missing job-specific keywords
- Data Analyst skills
- Skill gaps
- Business and analytical terminology

### 💀 Bullet Point Roast
The AI evaluates resume bullet points and identifies weak, generic, or passive descriptions.

### ✍️ AI Bullet Rewriter
For each weak bullet point, ResumeRoast AI provides:
- Original bullet
- Improved bullet
- Explanation of why the improved version is stronger

The system avoids inventing unsupported achievements and can use placeholders where actual metrics are required.

### 🚀 Improvement Plan
Provides prioritized recommendations for improving:
1. Resume impact and quantification
2. Project relevance
3. Technical and business keywords
4. Stakeholder communication
5. Data analysis positioning

### 🎯 Recruiter Verdict
Generates a final recruiter-style assessment with:
- Overall candidate evaluation
- Recruiter concerns
- Highest-priority improvements
- Final recommendations

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web application UI |
| Google Gemini API | AI-powered resume analysis |
| Pandas | Data processing and dashboard tables |
| PyPDF / PDF processing | Resume text extraction |
| python-docx | DOCX resume processing |
| Git & GitHub | Version control |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit UI]

    B --> C[Resume Upload]
    B --> D[Target Job Description]

    C --> E[Resume Text Extraction]
    D --> F[Job Description Processing]

    E --> G[Resume + Job Context]
    F --> G

    G --> H[Google Gemini API]

    H --> I[ATS Analysis]
    H --> J[Keyword Analysis]
    H --> K[Skill Gap Analysis]
    H --> L[Bullet Point Analysis]
    H --> M[Improvement Recommendations]

    I --> N[Recruiter Dashboard]
    J --> N
    K --> N
    L --> N
    M --> N

    N --> O[Final Recruiter Verdict]