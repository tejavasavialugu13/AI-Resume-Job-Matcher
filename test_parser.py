
from resume_parser import get_resume_info


# Change this to the location of your PDF resume
resume_path = "uploads/sample_resume.pdf"

try:
    result = get_resume_info(resume_path)

    print("\n========== RESUME ANALYSIS ==========")

    print("\nExtracted Resume Text:")
    print(result["text"])

    print("\n========== RESUME STATISTICS ==========")

    print("Total Words:", result["word_count"])
    print("Total Characters:", result["character_count"])
    print("Total Lines:", result["line_count"])

except Exception as error:
    print("Error:", error)
