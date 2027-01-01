# AI Resume ATS Scorer

## Project Description
AI Resume ATS Scorer is a Python-based web application that helps users analyze their resumes by comparing them with a job description.

It extracts text from PDF resumes, calculates a text similarity score, identifies matched and missing skills, and provides resume improvement suggestions.

## Features
- Upload resumes in PDF format.
- Extract text from PDF files.
- Calculate resume matching percentage.
- Identify matched skills.
- Identify missing skills.
- Provide resume improvement suggestions.
- Download analysis results as a PDF report.

## Technologies Used
- Python
- Streamlit
- PyPDF
- Scikit-learn
- ReportLab

## How to Run the Project

1. Install Python.
2. Download or clone this repository.
3. Install the required libraries:

   pip install -r requirements.txt

4. Run the application:

   python -m streamlit run app.py

5. Open the local website in your browser.

## Note
The matching percentage is based on text similarity and is not an official ATS score.