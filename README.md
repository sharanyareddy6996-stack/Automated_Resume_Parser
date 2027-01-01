# Automated AI Resume Parser

A beginner-friendly Python project that extracts basic information from resumes using text processing and NLTK.

## Features
- Upload PDF, DOCX, or TXT resumes.
- Extract email address and phone number using regular expressions.
- Identify skills using a configurable keyword list.
- Find a basic education section using heading detection.
- Estimate years of experience when a phrase such as "2 years" appears.
- Display the extracted information in a Streamlit web interface.

## Setup
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended):

   Windows:
   ```bash
   py -m venv venv
   venv\Scripts\activate
   ```

4. Install packages:
   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:
   ```bash
   streamlit run app.py
   ```

6. The app opens in your browser. Upload a PDF, DOCX, or TXT resume.

## How it works
1. Text extraction reads text from the uploaded document.
2. NLTK tokenization splits the text into tokens.
3. Regular expressions identify email, phone, and experience phrases.
4. Keyword matching identifies skills from the `SKILLS` list.
5. Heading detection collects the education section.

## Important limitations
This is a student/demo project, not a hiring decision system. It uses simple rules and keyword matching, so it may miss information or misclassify text. It does not reliably understand every resume layout, verify claims, or make candidate rankings. Always check the original resume and obtain permission before processing personal data.

## Suggested future improvements
- Add named-entity recognition for names, organizations, and dates.
- Add more skill synonyms and configurable categories.
- Improve section detection for different resume layouts.
- Export parsed results to CSV.
