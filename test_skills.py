
from resume_parser import get_resume_info
from matcher import analyze_skill_gap

resume = get_resume_info("uploads/sample_resume.pdf")

job_description = """
We are looking for a Python Developer.
Required skills:
Python, SQL, Machine Learning,
Data Structures, Java, React,
Django and Communication.
"""

result = analyze_skill_gap(
    resume["text"],
    job_description
)

print("\n========== SKILL GAP ANALYSIS ==========")
print("Resume Skills:", result["resume_skills"])
print("Required Skills:", result["required_skills"])
print("Matched Skills:", result["matched_skills"])
print("Missing Skills:", result["missing_skills"])
