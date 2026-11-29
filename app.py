
import streamlit as st
import os
import google.genai as genai
from pypdf import PdfReader

st.set_page_config(
    page_title="AI Career Assistant",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI Career Assistant")
st.write("Your personal AI partner for career planning, resumes and interviews.")

# API key and model
api_key = st.secrets.get("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY", ""))

MODEL_NAME = "gemini-3.1-flash-lite"

if not api_key:
    st.warning("Please add your Gemini API key in Streamlit Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)


def ask_ai(prompt):
    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"AI error: {str(e)}"


# Sidebar
st.sidebar.title("Career Assistant")
st.sidebar.write("Choose a tool from the tabs.")

tabs = st.tabs([
    "Career Chat",
    "Resume Analyzer",
    "Cover Letter",
    "LinkedIn Post",
    "Interview Prep",
    "Skill Gap",
    "Career Roadmap"
])


# 1. Career Chat
with tabs[0]:
    st.subheader("Career Guidance Chatbot")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    question = st.chat_input("Ask your career question...")

    if question:
        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = ask_ai(
                    "You are a helpful career guidance assistant. "
                    "Give practical, clear and beginner-friendly advice.\n\n"
                    + question
                )
                st.write(answer)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

    if st.button("Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()


# 2. Resume Analyzer
with tabs[1]:
    st.subheader("Resume Analyzer")

    resume_file = st.file_uploader(
        "Upload your resume PDF",
        type=["pdf"]
    )

    if resume_file:
        reader = PdfReader(resume_file)
        resume_text = ""

        for page in reader.pages:
            resume_text += page.extract_text() or ""

        st.text_area(
            "Extracted Resume Text",
            resume_text,
            height=200
        )

        if st.button("Analyze Resume"):
            with st.spinner("Analyzing resume..."):
                result = ask_ai(
                    "Analyze this resume. Give strengths, weaknesses, "
                    "skills, missing sections and improvement suggestions. "
                    "Do not invent information.\n\n"
                    + resume_text
                )
                st.write(result)


# 3. Cover Letter Generator
with tabs[2]:
    st.subheader("Cover Letter Generator")

    job_role = st.text_input("Job role")
    company = st.text_input("Company name")
    skills = st.text_area("Your skills and experience")

    if st.button("Generate Cover Letter"):
        prompt = (
            "Write a professional cover letter using only these details.\n"
            f"Job role: {job_role}\n"
            f"Company: {company}\n"
            f"Skills: {skills}"
        )

        with st.spinner("Writing cover letter..."):
            st.write(ask_ai(prompt))


# 4. LinkedIn Post
with tabs[3]:
    st.subheader("LinkedIn Post Generator")

    topic = st.text_input("Post topic")
    tone = st.selectbox(
        "Choose tone",
        ["Professional", "Friendly", "Inspirational"]
    )

    if st.button("Generate LinkedIn Post"):
        prompt = (
            f"Write a LinkedIn post about {topic}. "
            f"Use a {tone} tone. Keep it authentic and useful."
        )

        with st.spinner("Generating post..."):
            st.write(ask_ai(prompt))


# 5. Interview Preparation
with tabs[4]:
    st.subheader("Interview Preparation")

    interview_role = st.text_input("Interview job role")
    interview_type = st.selectbox(
        "Interview type",
        ["HR", "Technical", "General"]
    )

    if st.button("Generate Interview Questions"):
        prompt = (
            f"Create 10 {interview_type} interview questions "
            f"for the role of {interview_role}. "
            "Also provide sample answers and preparation tips."
        )

        with st.spinner("Preparing questions..."):
            st.write(ask_ai(prompt))


# 6. Skill Gap Analysis
with tabs[5]:
    st.subheader("Skill Gap Analysis")

    target_role = st.text_input("Your target career")
    current_skills = st.text_area("Your current skills")

    if st.button("Analyze Skill Gap"):
        prompt = (
            f"Target career: {target_role}\n"
            f"Current skills: {current_skills}\n\n"
            "Identify important missing skills, explain why they matter, "
            "and suggest beginner-friendly ways to learn them."
        )

        with st.spinner("Analyzing skills..."):
            st.write(ask_ai(prompt))


# 7. Career Roadmap
with tabs[6]:
    st.subheader("Career Learning Roadmap")

    career_goal = st.text_input("Your career goal")
    education = st.text_input("Your education")
    time_available = st.selectbox(
        "Time available",
        ["1 month", "3 months", "6 months", "1 year"]
    )

    if st.button("Create Career Roadmap"):
        prompt = (
            f"Create a realistic career roadmap.\n"
            f"Career goal: {career_goal}\n"
            f"Education: {education}\n"
            f"Time available: {time_available}\n\n"
            "Divide the roadmap into stages. Include skills, "
            "learning activities, projects and milestones."
        )

        with st.spinner("Creating roadmap..."):
            st.write(ask_ai(prompt))


st.sidebar.success("AI Career Assistant is ready!")
