
from resume_parser import get_resume_info
from matcher import calculate_similarity

resume = get_resume_info(
    "uploads/sample_resume.pdf"
)

job_description = """
We are looking for a Python Developer.

Required skills:
Python programming, SQL, machine learning,
data structures, problem solving and
software development.
"""

score = calculate_similarity(
    resume["text"],
    job_description
)

print("\n========== AI JOB MATCHING ==========")
print("Job: Python Developer")
print("Resume Match Score:", score, "%")
