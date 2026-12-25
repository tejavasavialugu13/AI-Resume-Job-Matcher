
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import re

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

model = None

SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "sql",
    "html",
    "css",
    "javascript",
    "react",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data structures",
    "algorithms",
    "flask",
    "django",
    "streamlit",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "git",
    "github",
    "communication",
    "problem solving"
]


def load_model():
    global model

    if model is None:
        print("Loading AI model...")
        model = SentenceTransformer(MODEL_NAME)

    return model


def calculate_similarity(resume_text, job_description):
    if not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    ai_model = load_model()

    embeddings = ai_model.encode(
        [resume_text, job_description]
    )

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    score = max(0, min(100, float(similarity) * 100))

    return round(score, 2)


def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return sorted(found_skills)


def analyze_skill_gap(resume_text, job_description):
    resume_skills = extract_skills(resume_text)
    required_skills = extract_skills(job_description)

    matched_skills = [
        skill for skill in required_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    return {
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }


def match_multiple_jobs(resume_text, jobs):
    results = []

    for job in jobs:
        score = calculate_similarity(
            resume_text,
            job["description"]
        )

        results.append({
            "title": job["title"],
            "match_score": score
        })

    return sorted(
        results,
        key=lambda item: item["match_score"],
        reverse=True
    )
