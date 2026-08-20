import os
import json
import re

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader
from docx import Document
from google import genai


# ============================================================
# CONFIGURATION
# ============================================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="ResumeRoast AI",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# SESSION STATE
# ============================================================

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "job_description" not in st.session_state:
    st.session_state.job_description = ""

if "analysis_complete" not in st.session_state:
    st.session_state.analysis_complete = False


# ============================================================
# CUSTOM STYLING
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 0;
    }

    .subtitle {
        font-size: 1.1rem;
        color: #777;
        margin-bottom: 2rem;
    }

    .roast-box {
        padding: 1.2rem;
        border-radius: 12px;
        border: 1px solid #444;
        background-color: #151515;
        color: white;
        line-height: 1.7;
    }

    .original-box {
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #c62828;
        background-color: #ffebee;
    }

    .improved-box {
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #2e7d32;
        background-color: #e8f5e9;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">🔥 ResumeRoast AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    "Your resume. The recruiter has no mercy."
    "</div>",
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("🎯 Recruiter Settings")

    recruiter_mode = st.selectbox(
        "Recruiter personality",
        [
            "Ruthless Silicon Valley Recruiter",
            "Strict Technical Recruiter",
            "Constructive Career Coach"
        ]
    )

    experience_level = st.selectbox(
        "Target experience level",
        [
            "Fresher / Entry Level",
            "1–2 Years",
            "3–5 Years",
            "5+ Years"
        ]
    )

    st.divider()

    st.markdown("### 📊 Analysis Includes")

    st.markdown(
        """
        - ATS compatibility
        - Keyword matching
        - Missing skills
        - Resume strengths
        - Weak bullet points
        - AI bullet rewriting
        - Recruiter verdict
        - Improvement suggestions
        """
    )

    st.divider()

    st.caption(
        "MirAI School of Technology • AI Capstone"
    )


# ============================================================
# EXTRACT RESUME TEXT
# ============================================================

def extract_resume_text(uploaded_file):

    if uploaded_file is None:
        return ""

    file_name = uploaded_file.name.lower()

    try:

        # ----------------------------------------------------
        # PDF
        # ----------------------------------------------------

        if file_name.endswith(".pdf"):

            reader = PdfReader(uploaded_file)

            pages = []

            for page in reader.pages:

                text = page.extract_text()

                if text:
                    pages.append(text)

            return "\n".join(pages)


        # ----------------------------------------------------
        # DOCX
        # ----------------------------------------------------

        if file_name.endswith(".docx"):

            document = Document(uploaded_file)

            paragraphs = [
                paragraph.text
                for paragraph in document.paragraphs
                if paragraph.text.strip()
            ]

            return "\n".join(paragraphs)


        # ----------------------------------------------------
        # TXT
        # ----------------------------------------------------

        if file_name.endswith(".txt"):

            return uploaded_file.getvalue().decode(
                "utf-8",
                errors="ignore"
            )


        return ""

    except Exception as error:

        st.error(
            f"Could not read the resume: {error}"
        )

        return ""


# ============================================================
# CLEAN TEXT
# ============================================================

def clean_text(text):

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# ============================================================
# GEMINI RESUME ANALYSIS
# ============================================================

def analyze_resume(
    resume_text,
    job_description,
    recruiter_mode,
    experience_level
):

    if not API_KEY:

        raise ValueError(
            "GEMINI_API_KEY is not configured."
        )


    client = genai.Client(
        api_key=API_KEY
    )


    # ========================================================
    # SYSTEM INSTRUCTION
    # ========================================================

    system_instruction = f"""
You are a {recruiter_mode} evaluating a candidate for a
{experience_level} position.

You are NOT a generic chatbot.

Your job is to critically compare the candidate's resume
against the target job description.

Be direct, specific, evidence-based, and constructive.

Analyze:

1. ATS compatibility
2. Relevant keywords
3. Missing keywords
4. Technical skill gaps
5. Weak resume bullets
6. Strong resume sections
7. Quantification opportunities
8. Recruiter concerns
9. Actionable improvement recommendations
10. Improved versions of weak resume bullets

IMPORTANT BULLET REWRITING RULES:

- Identify up to 3 of the weakest or least impactful bullets.
- For every weak bullet identified, create an improved version.
- The bullet_rewrites array should contain up to 3 items.
- If weak bullets exist, do NOT return an empty bullet_rewrites array.
- Preserve the candidate's actual experience and technologies.
- NEVER invent achievements, employers, responsibilities,
  projects, or statistics.
- If a useful metric is missing, use a placeholder such as
  [X%], [N+ records], [X users], or [X hours].
- Improved bullets should preferably follow:

  Action + Tool/Method + Task + Result/Impact

- Use strong action verbs where appropriate:
  analyzed, built, automated, optimized, identified,
  visualized, evaluated, developed, improved, transformed.

- The reason field must explain exactly why the rewritten
  bullet is stronger for the target job.

Do not invent experience that is not present in the resume.

Return ONLY valid JSON matching the requested structure.
"""


    # ========================================================
    # DYNAMIC CONTEXT
    # ========================================================

    prompt = f"""
CANDIDATE RESUME
================

{resume_text}


TARGET JOB DESCRIPTION
======================

{job_description}


Analyze the resume against the target job description.

Return ONLY JSON using exactly this structure:

{{
    "ats_score": 0,

    "keyword_match_percentage": 0,

    "overall_rating": "string",

    "score_breakdown": {{
        "technical_skills": 0,
        "keywords": 0,
        "experience_relevance": 0,
        "project_relevance": 0,
        "impact_and_quantification": 0
    }},

    "strong_sections": [
        "string"
    ],

    "section_analysis": [
        {{
            "section": "Experience",
            "rating": "Strong",
            "feedback": "string"
        }}
    ],

    "matched_keywords": [
        "string"
    ],

    "missing_keywords": [
        "string"
    ],

    "skill_gaps": [
        "string"
    ],

    "weak_bullets": [
        "string"
    ],

    "bullet_rewrites": [
        {{
            "original": "string",
            "improved": "string",
            "reason": "string"
        }}
    ],

    "improvement_suggestions": [
        "string"
    ],

    "recruiter_concerns": [
        "string"
    ],

    "recruiter_verdict": "string",

    "priority_actions": [
        "string"
    ]
}}
"""


    # ========================================================
    # GEMINI API CALL
    # ========================================================

    response = client.models.generate_content(

        model="gemini-3.6-flash",

        contents=prompt,

        config={
            "system_instruction": system_instruction,
            "response_mime_type": "application/json"
        }
    )


    return json.loads(response.text)


# ============================================================
# MAIN INPUT FORM
# ============================================================

st.markdown(
    "## 📄 Candidate Analysis"
)


with st.form("resume_analysis_form"):

    col1, col2 = st.columns(2)


    # --------------------------------------------------------
    # RESUME
    # --------------------------------------------------------

    with col1:

        st.subheader("📄 Your Resume")

        uploaded_resume = st.file_uploader(
            "Upload your resume",
            type=[
                "pdf",
                "docx",
                "txt"
            ],
            help="PDF, DOCX or TXT"
        )


    # --------------------------------------------------------
    # JOB DESCRIPTION
    # --------------------------------------------------------

    with col2:

        st.subheader("💼 Target Job")

        job_description = st.text_area(
            "Paste the job description",
            height=220,
            placeholder=(
                "Paste the complete job description "
                "you want to target..."
            )
        )


    st.divider()


    submitted = st.form_submit_button(
        "🔥 Roast My Resume",
        use_container_width=True,
        type="primary"
    )


# ============================================================
# FORM SUBMISSION
# ============================================================

if submitted:

    # --------------------------------------------------------
    # VALIDATION
    # --------------------------------------------------------

    if uploaded_resume is None:

        st.error(
            "Please upload your resume first."
        )

        st.stop()


    if not job_description.strip():

        st.error(
            "Please paste a target job description."
        )

        st.stop()


    # --------------------------------------------------------
    # EXTRACT RESUME
    # --------------------------------------------------------

    with st.spinner(
        "📄 Reading your resume..."
    ):

        resume_text = extract_resume_text(
            uploaded_resume
        )

        resume_text = clean_text(
            resume_text
        )


    if not resume_text:

        st.error(
            "No readable text was found in the resume."
        )

        st.stop()


    # --------------------------------------------------------
    # SAVE STATE
    # --------------------------------------------------------

    st.session_state.resume_text = resume_text

    st.session_state.job_description = (
        job_description
    )


    # --------------------------------------------------------
    # GEMINI
    # --------------------------------------------------------

    with st.spinner(
        "🤖 The recruiter is sharpening the knife..."
    ):

        try:

            analysis = analyze_resume(
                resume_text=resume_text,
                job_description=job_description,
                recruiter_mode=recruiter_mode,
                experience_level=experience_level
            )

            st.session_state.analysis = analysis

            st.session_state.analysis_complete = True

        except json.JSONDecodeError:

            st.error(
                "Gemini returned an invalid analysis format. "
                "Please try again."
            )

            st.session_state.analysis_complete = False

        except Exception as error:

            st.error(
                f"Gemini analysis failed: {error}"
            )

            st.session_state.analysis_complete = False


# ============================================================
# RESULTS
# ============================================================

if (
    st.session_state.analysis_complete
    and st.session_state.analysis
):

    analysis = st.session_state.analysis


    # ========================================================
    # DASHBOARD HEADER
    # ========================================================

    st.divider()

    st.markdown(
        "## 📊 Recruiter Dashboard"
    )


    # ========================================================
    # KPI VALUES
    # ========================================================

    ats_score = int(
        analysis.get(
            "ats_score",
            0
        )
    )


    keyword_match = int(
        analysis.get(
            "keyword_match_percentage",
            0
        )
    )


    skill_gap_count = len(
        analysis.get(
            "skill_gaps",
            []
        )
    )


    missing_keyword_count = len(
        analysis.get(
            "missing_keywords",
            []
        )
    )


    # ========================================================
    # KPI CARDS
    # ========================================================

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.metric(
            "🎯 ATS Score",
            f"{ats_score}/100",
            delta=(
                "Strong"
                if ats_score >= 75
                else "Needs Work"
            )
        )


    with col2:

        st.metric(
            "🔑 Keyword Match",
            f"{keyword_match}%"
        )


    with col3:

        st.metric(
            "🧩 Skill Gaps",
            skill_gap_count,
            delta=(
                "Review"
                if skill_gap_count > 0
                else "None"
            )
        )


    with col4:

        st.metric(
            "⚠️ Missing Keywords",
            missing_keyword_count
        )


    # ========================================================
    # ATS SCORE BREAKDOWN
    # ========================================================

    st.subheader(
        "📈 ATS Score Breakdown"
    )


    score_breakdown = analysis.get(
        "score_breakdown",
        {}
    )


    score_df = pd.DataFrame(
        {
            "Category": [
                "Technical Skills",
                "Keywords",
                "Experience Relevance",
                "Project Relevance",
                "Impact & Quantification"
            ],

            "Score": [
                int(
                    score_breakdown.get(
                        "technical_skills",
                        0
                    )
                ),

                int(
                    score_breakdown.get(
                        "keywords",
                        0
                    )
                ),

                int(
                    score_breakdown.get(
                        "experience_relevance",
                        0
                    )
                ),

                int(
                    score_breakdown.get(
                        "project_relevance",
                        0
                    )
                ),

                int(
                    score_breakdown.get(
                        "impact_and_quantification",
                        0
                    )
                )
            ]
        }
    )


    chart_col, table_col = st.columns(
        [2, 1]
    )


    with chart_col:

        st.bar_chart(
            score_df.set_index("Category"),
            y="Score"
        )


    with table_col:

        st.dataframe(
            score_df,
            use_container_width=True,
            hide_index=True
        )


    # ========================================================
    # OVERALL RATING
    # ========================================================

    st.subheader(
        "🏆 Overall Recruiter Rating"
    )


    st.info(
        analysis.get(
            "overall_rating",
            "Not available"
        )
    )


    # ========================================================
    # SECTION ANALYSIS
    # ========================================================

    st.subheader(
        "📑 Resume Section Analysis"
    )


    section_analysis = analysis.get(
        "section_analysis",
        []
    )


    if section_analysis:

        section_df = pd.DataFrame(
            section_analysis
        )


        if not section_df.empty:

            st.dataframe(
                section_df,
                use_container_width=True,
                hide_index=True
            )

    else:

        st.info(
            "No section-level analysis available."
        )


    # ========================================================
    # TWO-COLUMN ANALYSIS
    # ========================================================

    left, right = st.columns(2)


    # --------------------------------------------------------
    # LEFT COLUMN
    # --------------------------------------------------------

    with left:

        with st.expander(
            "✅ Strong Sections",
            expanded=True
        ):

            strong_sections = analysis.get(
                "strong_sections",
                []
            )


            for item in strong_sections:

                st.success(
                    f"• {item}"
                )


        with st.expander(
            "🔑 Matched Keywords",
            expanded=True
        ):

            keywords = analysis.get(
                "matched_keywords",
                []
            )


            if keywords:

                keyword_df = pd.DataFrame(
                    {
                        "Matched Keyword": keywords
                    }
                )


                st.dataframe(
                    keyword_df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.write(
                    "No matched keywords returned."
                )


    # --------------------------------------------------------
    # RIGHT COLUMN
    # --------------------------------------------------------

    with right:

        with st.expander(
            "❌ Missing Keywords",
            expanded=True
        ):

            missing = analysis.get(
                "missing_keywords",
                []
            )


            for item in missing:

                st.error(
                    f"• {item}"
                )


        with st.expander(
            "🧩 Skill Gaps",
            expanded=True
        ):

            gaps = analysis.get(
                "skill_gaps",
                []
            )


            for item in gaps:

                st.warning(
                    f"• {item}"
                )


    # ========================================================
    # BULLET POINT ROAST
    # ========================================================

    st.divider()

    st.subheader(
        "💀 Bullet Point Roast"
    )


    weak_bullets = analysis.get(
        "weak_bullets",
        []
    )


    if weak_bullets:

        for index, bullet in enumerate(
            weak_bullets,
            start=1
        ):

            st.error(
                f"**{index}.** {bullet}"
            )

    else:

        st.success(
            "No major weak bullets detected."
        )


    # ========================================================
    # AI BULLET REWRITER
    # ========================================================

    st.subheader(
        "✍️ AI Bullet Rewriter"
    )


    bullet_rewrites = analysis.get(
        "bullet_rewrites",
        []
    )


    if bullet_rewrites:

        for index, item in enumerate(
            bullet_rewrites[:3],
            start=1
        ):

            st.markdown(
                f"### Bullet {index}"
            )


            col1, col2 = st.columns(2)


            # ------------------------------------------------
            # ORIGINAL
            # ------------------------------------------------

            with col1:

                st.markdown(
                    "#### ❌ Original"
                )

                original = item.get(
                    "original",
                    ""
                )


                st.markdown(
                    f"""
                    <div class="original-box">
                    {original}
                    </div>
                    """,
                    unsafe_allow_html=True
                )


            # ------------------------------------------------
            # IMPROVED
            # ------------------------------------------------

            with col2:

                st.markdown(
                    "#### ✅ Improved"
                )

                improved = item.get(
                    "improved",
                    ""
                )


                st.markdown(
                    f"""
                    <div class="improved-box">
                    {improved}
                    </div>
                    """,
                    unsafe_allow_html=True
                )


            # ------------------------------------------------
            # REASON
            # ------------------------------------------------

            reason = item.get(
                "reason",
                ""
            )


            if reason:

                st.info(
                    f"💡 **Why this is better:** {reason}"
                )


            st.divider()


    else:

        st.warning(
            "The AI did not return rewritten bullets "
            "for this analysis. Try running the analysis again."
        )


    # ========================================================
    # IMPROVEMENT PLAN
    # ========================================================

    st.subheader(
        "🚀 Improvement Plan"
    )


    recommendations = analysis.get(
        "improvement_suggestions",
        []
    )


    recommendation_df = pd.DataFrame(
        {
            "Priority": range(
                1,
                len(recommendations) + 1
            ),

            "Recommendation": recommendations
        }
    )


    if not recommendation_df.empty:

        st.data_editor(
            recommendation_df,
            use_container_width=True,
            hide_index=True,
            disabled=[
                "Priority"
            ]
        )


    # ========================================================
    # RECRUITER CONCERNS
    # ========================================================

    with st.expander(
        "🚨 Recruiter Concerns"
    ):

        concerns = analysis.get(
            "recruiter_concerns",
            []
        )


        for concern in concerns:

            st.warning(
                f"• {concern}"
            )


    # ========================================================
    # FINAL VERDICT
    # ========================================================

    st.divider()

    st.subheader(
        "🎤 Final Recruiter Verdict"
    )


    verdict = analysis.get(
        "recruiter_verdict",
        "No verdict available."
    )


    st.markdown(
        f"""
        <div class="roast-box">

        {verdict}

        </div>
        """,
        unsafe_allow_html=True
    )


    # ========================================================
    # PRIORITY ACTIONS
    # ========================================================

    with st.expander(
        "🔥 Fix These First",
        expanded=True
    ):

        actions = analysis.get(
            "priority_actions",
            []
        )


        for number, action in enumerate(
            actions,
            start=1
        ):

            st.markdown(
                f"**{number}.** {action}"
            )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "ResumeRoast AI • Built for MirAI School of Technology "
    "B.Tech AI Capstone"
)