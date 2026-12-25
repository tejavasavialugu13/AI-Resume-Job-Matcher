
import streamlit as st
import pymupdf

from matcher import (
    calculate_similarity,
    analyze_skill_gap,
    match_multiple_jobs
)

from report_generator import generate_pdf_report


st.set_page_config(
    page_title="AI Resume & Job Matcher",
    page_icon="📄",
    layout="wide"
)

st.title("AI Resume & Job Matcher")

st.write(
    "Analyze your resume, identify missing skills, "
    "and discover suitable job roles using AI."
)

st.divider()


# PREDEFINED JOB ROLES

JOB_ROLES = [
    {
        "title": "Python Developer",
        "description": """
        Python programming, SQL, data structures,
        problem solving, software development,
        Flask, Django and API development.
        """
    },
    {
        "title": "Data Analyst",
        "description": """
        Python, SQL, Excel, statistics,
        data analysis, data visualization,
        Pandas, NumPy and Power BI.
        """
    },
    {
        "title": "Machine Learning Engineer",
        "description": """
        Python, machine learning, deep learning,
        artificial intelligence, TensorFlow,
        PyTorch, scikit-learn and data science.
        """
    },
    {
        "title": "Web Developer",
        "description": """
        HTML, CSS, JavaScript, React,
        frontend development, backend development,
        Python, Flask and web technologies.
        """
    }
]


# RESUME UPLOAD

uploaded_file = st.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"]
)


# OPTIONAL JOB DESCRIPTION

job_description = st.text_area(
    "Paste a specific job description (optional)",
    height=180,
    placeholder="Enter a job description to perform a detailed analysis..."
)


analyze_button = st.button(
    "Analyze Resume",
    type="primary"
)


# RESUME ANALYSIS

if analyze_button:

    if uploaded_file is None:

        st.error("Please upload a PDF resume.")

    else:

        try:

            with st.spinner("Analyzing your resume..."):

                document = pymupdf.open(
                    stream=uploaded_file.getvalue(),
                    filetype="pdf"
                )

                resume_text = "\n".join(
                    page.get_text("text")
                    for page in document
                ).strip()

                document.close()

                if not resume_text:

                    st.error(
                        "No readable text found in this PDF."
                    )

                    st.stop()

                # MULTIPLE JOB MATCHING

                job_results = match_multiple_jobs(
                    resume_text,
                    JOB_ROLES
                )

                # SPECIFIC JOB ANALYSIS

                specific_score = None
                skills = None

                if job_description.strip():

                    specific_score = calculate_similarity(
                        resume_text,
                        job_description
                    )

                    skills = analyze_skill_gap(
                        resume_text,
                        job_description
                    )


            st.success("Analysis completed!")

            st.divider()


            # 1. MULTIPLE JOB MATCHING

            st.header("1. Multiple Job Matching")

            for index, job in enumerate(
                job_results,
                start=1
            ):

                st.subheader(
                    f"{index}. {job['title']}"
                )

                st.metric(
                    "Semantic Similarity",
                    f"{job['match_score']:.2f}%"
                )

                st.progress(
                    int(job["match_score"])
                )


            st.caption(
                "Job rankings are based on semantic similarity, "
                "not hiring probability or verified eligibility."
            )


            # 2. SPECIFIC JOB ANALYSIS

            if specific_score is not None:

                st.divider()

                st.header("2. Specific Job Analysis")

                st.metric(
                    "Semantic Similarity",
                    f"{specific_score:.2f}%"
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.subheader("Matched Skills")

                    if skills["matched_skills"]:

                        for skill in skills["matched_skills"]:
                            st.success(
                                f"✓ {skill.title()}"
                            )

                    else:

                        st.info("No matching skills found.")


                with col2:

                    st.subheader("Missing Skills")

                    if skills["missing_skills"]:

                        for skill in skills["missing_skills"]:
                            st.error(
                                f"✗ {skill.title()}"
                            )

                    else:

                        st.success("No missing skills found.")


                st.subheader("All Resume Skills")

                st.write(
                    ", ".join(skills["resume_skills"])
                    if skills["resume_skills"]
                    else "No recognized skills found."
                )


                st.subheader("Required Job Skills")

                st.write(
                    ", ".join(skills["required_skills"])
                    if skills["required_skills"]
                    else "No recognized skills found."
                )


            # 3. EXTRACTED RESUME TEXT

            st.divider()

            st.header("3. Extracted Resume Text")

            st.text_area(
                "Resume Content",
                resume_text,
                height=250
            )


            # 4. PDF REPORT GENERATION

            st.divider()

            st.header("4. Download Analysis Report")

            pdf_report = generate_pdf_report(
                resume_text,
                job_results,
                skills,
                specific_score
            )

            st.download_button(
                label="Download PDF Report",
                data=pdf_report,
                file_name="AI_Resume_Analysis_Report.pdf",
                mime="application/pdf"
            )


        except Exception as error:

            st.error(
                f"Analysis failed: {error}"
            )
