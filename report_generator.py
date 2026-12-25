
import pymupdf
from datetime import datetime


def generate_pdf_report(
    resume_text,
    job_results,
    skills=None,
    specific_score=None
):
    document = pymupdf.open()
    page = document.new_page()

    width = page.rect.width
    y = 55

    def add_text(text, size=11, bold=False):
        nonlocal page, y

        font = "hebo" if bold else "helv"

        if y > 760:
            page = document.new_page()
            y = 55

        page.insert_text(
            (50, y),
            str(text),
            fontsize=size,
            fontname=font
        )

        y += size + 10

    add_text("AI RESUME & JOB MATCHER", 20, True)
    add_text("Resume Analysis Report", 15, True)
    add_text(
        f"Generated: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
    )

    y += 15

    add_text("JOB MATCHING RESULTS", 14, True)

    for index, job in enumerate(job_results, start=1):
        add_text(
            f"{index}. {job['title']} - "
            f"{job['match_score']:.2f}%"
        )

    if specific_score is not None:
        y += 10
        add_text("SPECIFIC JOB MATCH", 14, True)
        add_text(
            f"Semantic Similarity: {specific_score:.2f}%"
        )

    if skills is not None:
        y += 10
        add_text("SKILL GAP ANALYSIS", 14, True)

        add_text("Matched Skills:", 12, True)

        for skill in skills["matched_skills"]:
            add_text(f"- {skill.title()}")

        add_text("Missing Skills:", 12, True)

        for skill in skills["missing_skills"]:
            add_text(f"- {skill.title()}")

    y += 10
    add_text("RESUME STATISTICS", 14, True)

    add_text(f"Total Words: {len(resume_text.split())}")
    add_text(f"Total Characters: {len(resume_text)}")

    y += 10
    add_text(
        "Note: Similarity scores are not hiring probabilities.",
        9
    )

    pdf_bytes = document.tobytes()
    document.close()

    return pdf_bytes
