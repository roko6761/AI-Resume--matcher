# Resume & Job Description Matcher

A beginner-friendly Streamlit app that compares skills mentioned in resume text with skills detected in a job description.

## Features
- Resume and job-description text input
- Detects skills from a built-in list
- Shows matching and missing skills
- Calculates a keyword-overlap percentage
- Downloads a plain-text report

## Tech stack
- Python
- Streamlit
- Regular expressions

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL shown in the terminal (usually http://localhost:8501).

## How the score works
The score is:

`(detected skills found in both texts / detected skills in the job description) * 100`

This is a simple keyword-overlap score. It is not an ATS score, an AI model evaluation, or a prediction of hiring success.

## Future improvements
- Upload PDF and DOCX resumes
- Add editable skill categories
- Add semantic matching using sentence embeddings
- Save analysis history
