# 🔥 ResumeRoast AI

> Your resume. The recruiter has no mercy.

ResumeRoast AI is an AI-powered resume analysis and optimization tool designed to help students and entry-level candidates improve their resumes for specific job descriptions.

The application analyzes a candidate's resume against a target job description and provides recruiter-style feedback, ATS analysis, skill-gap identification, and AI-powered bullet-point improvements.

## 🚀 Live Demo

🌐 **[Open ResumeRoast AI](https://capstone-project-4x83cg9ysxqhbjfeu9nftp.streamlit.app/)**

## ✨ Features

### 📄 Resume Analysis

- Upload PDF, DOCX, or TXT resumes
- Extract and analyze resume content
- Compare resume against a target job description

### 🎯 ATS Analysis

- ATS compatibility score
- Keyword matching percentage
- Technical skill evaluation
- Experience relevance
- Project relevance
- Impact and quantification analysis

### 🔑 Keyword Analysis

- Matched keywords
- Missing keywords
- Skill gaps
- Job-specific terminology recommendations

### 💀 Bullet Point Roast

Identifies weak, generic, or passive resume bullet points and explains why they need improvement.

### ✍️ AI Bullet Rewriter

Generates stronger, result-oriented bullet points using:

- Action verbs
- Relevant technical skills
- Quantifiable impact
- Job-specific terminology

The system avoids inventing unsupported achievements and can use placeholders where actual metrics are required.

### 📊 Recruiter Dashboard

Provides a recruiter-style summary including:

- ATS score
- Keyword match
- Skill gaps
- Missing keywords
- Strong resume sections
- Recruiter concerns
- Improvement priorities
- Final recruiter verdict

### 🎯 Recruiter Personalization

Users can select:

- Recruiter personality
- Target experience level

This allows the analysis to adapt to different recruiting perspectives.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web application UI |
| Google Gemini API | AI-powered resume analysis |
| Pandas | Data processing and dashboard tables |
| PyPDF | PDF resume processing |
| python-docx | DOCX resume processing |
| Git & GitHub | Version control |

---

## 🏗️ Project Architecture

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
```

---

## 🔄 Analysis Workflow

```text
Resume Upload
      ↓
Resume Text Extraction
      ↓
Target Job Description
      ↓
Resume + Job Context
      ↓
Gemini AI Analysis
      ↓
Structured Analysis
      ↓
ATS Score + Keyword Analysis
      ↓
Skill Gap Detection
      ↓
Bullet Point Roast
      ↓
AI Bullet Rewriting
      ↓
Improvement Plan
      ↓
Recruiter Verdict
```

---

## 📁 Project Structure

```text
ResumeRoast-AI/
│
├── app.py
├── app_backup_working.py
├── README.md
├── requirements.txt
├── .gitignore
└── .env
```

> `.env` contains the Gemini API key and is intentionally excluded from GitHub through `.gitignore`.

---

## 🔐 API Configuration

The application uses the Google Gemini API for AI-powered resume analysis.

For local development, create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

For Streamlit Cloud deployment, configure the API key through Streamlit Secrets.

⚠️ **Never commit API keys or `.env` files to GitHub.**

---

## ▶️ Run Locally

Clone the repository:

```bash
git clone https://github.com/jiya12630/Capstone-Project.git
cd Capstone-Project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the Gemini API key in `.env`:

```env
GEMINI_API_KEY=your_api_key_here
```

Run the application:

```bash
streamlit run app.py
```

The application will open in your browser.

---

## ☁️ Deployment

The application is deployed using Streamlit Community Cloud.

### Deployment Configuration

```text
Repository: jiya12630/Capstone-Project
Branch: main
Main file: app.py
```

### Live Application

🌐 **[ResumeRoast AI - Live Application](https://capstone-project-4x83cg9ysxqhbjfeu9nftp.streamlit.app/)**

---

## 🎯 Example Use Case

A candidate applying for a Data Analyst position can upload their resume and paste a target job description.

ResumeRoast AI can identify:

- ATS compatibility
- Technical skill alignment
- Missing keywords
- Skill gaps
- Project relevance
- Weak resume bullets
- Quantification opportunities
- Recruiter concerns
- Job-specific improvement areas

The candidate receives a recruiter-style evaluation instead of a generic chatbot response.

---

## 🧠 AI Analysis Approach

ResumeRoast AI uses Google Gemini to evaluate the relationship between:

```text
Candidate Resume
       +
Target Job Description
       ↓
Contextual AI Analysis
       ↓
Recruiter-Oriented Feedback
       ↓
Actionable Resume Improvements
```

The AI is instructed to analyze the candidate against the specific target job and avoid fabricating experience or achievements.

---

## 🎓 Project Objective

The objective of ResumeRoast AI is to help students and early-career candidates understand how their resume performs against a specific job description and identify concrete improvements before applying.

The project demonstrates practical use of:

- Generative AI
- Prompt engineering
- Natural-language processing
- Data processing
- Interactive dashboards
- AI-powered career tools

---

## 👩‍💻 Author

**Jiya**

B.Tech Data Science  
Guru Tegh Bahadur Fourth Centenary Engineering College

---

## 📌 Project Status

**Status: ✅ Deployed & Working**

Core resume analysis, ATS scoring, keyword matching, skill-gap analysis, AI bullet rewriting, improvement recommendations, and recruiter verdict are implemented.

---

⭐ If you find the project useful, consider giving the repository a star!