import re
import streamlit as st
import nltk
from nltk.tokenize import word_tokenize
from pypdf import PdfReader
from docx import Document

# Download the tokenizer data once, if it is not already available.
try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt", quiet=True)
try:
    nltk.data.find("tokenizers/punkt_tab")
except LookupError:
    nltk.download("punkt_tab", quiet=True)

SKILLS = [
    "python", "java", "c", "c++", "sql", "mysql", "mongodb",
    "html", "css", "javascript", "react", "node.js", "django",
    "flask", "machine learning", "deep learning", "data analysis",
    "nlp", "nltk", "pandas", "numpy", "excel", "power bi",
    "git", "github", "communication", "teamwork"
]

def read_resume(uploaded_file):
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if name.endswith(".docx"):
        doc = Document(uploaded_file)
        return "\n".join(p.text for p in doc.paragraphs)
    return uploaded_file.getvalue().decode("utf-8", errors="ignore")

def extract_email(text):
    match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    return match.group(0) if match else "Not found"

def extract_phone(text):
    match = re.search(r"(?<!\d)(?:\+?\d[\d\s().-]{8,}\d)(?!\d)", text)
    return match.group(0).strip() if match else "Not found"

def extract_section(text, headings):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    start = None
    for i, line in enumerate(lines):
        if any(h in line.lower() for h in headings):
            start = i + 1
            break
    if start is None:
        return "Section not clearly identified"
    collected = []
    stop_words = ["skills", "education", "experience", "projects", "certifications"]
    for line in lines[start:]:
        if any(w == line.lower().strip(": ") for w in stop_words):
            break
        collected.append(line)
    return "\n".join(collected[:12]) or "No details found"

def parse_resume(text):
    tokens = word_tokenize(text.lower())
    token_set = set(tokens)
    found_skills = [skill for skill in SKILLS if skill in text.lower()]
    # A simple phrase-based experience estimate; it does not verify employment dates.
    exp_matches = re.findall(r"(\d{1,2})\s*\+?\s*years?", text.lower())
    experience = f"{exp_matches[0]} year(s) mentioned" if exp_matches else "Not clearly found"
    return {
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": found_skills,
        "experience": experience,
        "education": extract_section(text, ["education", "academic qualification"]),
        "tokens": len(tokens)
    }

st.set_page_config(page_title="AI Resume Parser", page_icon="📄", layout="wide")
st.title("📄 Automated AI Resume Parser")
st.write("Upload a PDF, DOCX, or TXT resume to extract basic candidate information.")
st.info("This is a learning/demo project. Review extracted details manually; results may be incomplete.")

uploaded = st.file_uploader("Choose a resume", type=["pdf", "docx", "txt"])
if uploaded:
    try:
        resume_text = read_resume(uploaded)
        if not resume_text.strip():
            st.error("No readable text was found in this file.")
        else:
            result = parse_resume(resume_text)
            left, right = st.columns(2)
            with left:
                st.subheader("Candidate details")
                st.write("**Email:**", result["email"])
                st.write("**Phone:**", result["phone"])
                st.write("**Experience:**", result["experience"])
                st.write("**Education:**")
                st.text(result["education"])
            with right:
                st.subheader("Extracted skills")
                if result["skills"]:
                    st.write(", ".join(result["skills"]))
                else:
                    st.write("No listed skills matched the current keyword list.")
                st.metric("Tokens identified", result["tokens"])
            with st.expander("View extracted resume text"):
                st.text(resume_text)
    except Exception as error:
        st.error(f"Could not parse this file: {error}")
