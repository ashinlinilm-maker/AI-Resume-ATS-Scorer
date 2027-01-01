import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO


# PDF Report Function
def create_pdf_report(score, matched_skills, missing_skills, suggestions):

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)

    pdf.setTitle("Resume Analysis Report")

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, 800, "AI Resume ATS Scorer")

    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, 760, "Resume Analysis Report")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, 720, f"Matching Score: {score}%")

    y = 680

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Matched Skills:")
    y -= 25

    pdf.setFont("Helvetica", 11)

    for skill in matched_skills:
        if y < 60:
            pdf.showPage()
            y = 800
            pdf.setFont("Helvetica", 11)

        pdf.drawString(70, y, "- " + skill)
        y -= 20

    y -= 15

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Missing Skills:")
    y -= 25

    pdf.setFont("Helvetica", 11)

    for skill in missing_skills:
        if y < 60:
            pdf.showPage()
            y = 800
            pdf.setFont("Helvetica", 11)

        pdf.drawString(70, y, "- " + skill)
        y -= 20

    y -= 15

    if y < 60:
        pdf.showPage()
        y = 800

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Improvement Suggestions:")
    y -= 25

    pdf.setFont("Helvetica", 11)

    for suggestion in suggestions:
        if y < 60:
            pdf.showPage()
            y = 800
            pdf.setFont("Helvetica", 11)

        pdf.drawString(70, y, "- " + suggestion[:90])
        y -= 25

    pdf.save()

    buffer.seek(0)

    return buffer.getvalue()


# Website Configuration
st.set_page_config(
    page_title="AI Resume ATS Scorer",
    page_icon="📄",
    layout="wide"
)


# Website Design
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #183153;
    text-align: center;
}
.stButton button {
    background-color: #183153;
    color: white;
    border-radius: 8px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)


# Main Heading
st.title("🤖 AI Resume ATS Scorer")

st.markdown(
    "<p style='text-align:center;'>"
    "Analyze your resume and discover how well it matches a job description."
    "</p>",
    unsafe_allow_html=True
)

st.divider()


# Resume Upload
st.subheader("📄 1. Upload Your Resume")

resume = st.file_uploader(
    "Choose your resume (PDF)",
    type=["pdf"],
    key="resume_upload"
)


# Job Description
st.subheader("💼 2. Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=180
)


# Analyze Button
if st.button("🔍 Analyze My Resume"):

    if resume is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter the job description.")

    else:

        # Extract PDF Text
        pdf_reader = PdfReader(resume)

        resume_text = ""

        for page in pdf_reader.pages:
            resume_text += page.extract_text() or ""

        if not resume_text.strip():

            st.error("No readable text found in this PDF.")

        else:

            st.success("Resume analyzed successfully!")

            # Calculate Matching Score
            vectorizer = TfidfVectorizer()

            vectors = vectorizer.fit_transform(
                [resume_text, job_description]
            )

            similarity = cosine_similarity(
                vectors[0:1], vectors[1:2]
            )[0][0]

            score = round(similarity * 100, 2)

            # Skill Matching
            skills = [
                "Python",
                "Java",
                "C++",
                "SQL",
                "HTML",
                "CSS",
                "JavaScript",
                "Machine Learning",
                "Data Science",
                "Communication",
                "Problem-solving"
            ]

            resume_lower = resume_text.lower()
            job_lower = job_description.lower()

            required_skills = [
                skill for skill in skills
                if skill.lower() in job_lower
            ]

            matched_skills = [
                skill for skill in required_skills
                if skill.lower() in resume_lower
            ]

            missing_skills = [
                skill for skill in required_skills
                if skill.lower() not in resume_lower
            ]

            # ATS Results
            st.divider()

            st.header("📊 3. ATS Analysis Results")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Matching Score", f"{score}%")

            with col2:
                st.metric("Matched Skills", len(matched_skills))

            with col3:
                st.metric("Missing Skills", len(missing_skills))

            st.progress(score / 100)

            left, right = st.columns(2)

            with left:

                st.subheader("✅ Matched Skills")

                if matched_skills:
                    for skill in matched_skills:
                        st.write("✔️", skill)
                else:
                    st.write("No matching skills found.")

            with right:

                st.subheader("❌ Missing Skills")

                if missing_skills:
                    for skill in missing_skills:
                        st.write("•", skill)
                else:
                    st.write("No missing skills found.")

            # Improvement Suggestions
            st.divider()

            st.header("💡 4. Resume Improvement Suggestions")

            suggestions = []

            if missing_skills:
                suggestions.append(
                    "Consider learning or highlighting these required skills: "
                    + ", ".join(missing_skills)
                )

            if "project" not in resume_lower:
                suggestions.append(
                    "Add a Projects section to showcase practical experience."
                )

            if "certification" not in resume_lower:
                suggestions.append(
                    "Include relevant certifications."
                )

            if "education" not in resume_lower:
                suggestions.append(
                    "Add your educational qualifications."
                )

            if suggestions:
                for suggestion in suggestions:
                    st.info("💡 " + suggestion)
            else:
                st.success(
                    "Your resume contains the checked skills and sections. "
                    "Keep improving it with relevant achievements."
                )

            # PDF Download
            st.divider()

            st.header("📥 5. Download Analysis Report")

            pdf_report = create_pdf_report(
                score,
                matched_skills,
                missing_skills,
                suggestions
            )

            st.download_button(
                label="📥 Download Resume Analysis Report",
                data=pdf_report,
                file_name="Resume_Analysis_Report.pdf",
                mime="application/pdf"
            )

            # Extracted Resume Text
            with st.expander("📃 View Extracted Resume Text"):
                st.write(resume_text)

            st.caption(
                "Note: This percentage is based on text similarity. "
                "It is not an official ATS score."
            )