# AI Resume & Job Matcher

🚀 **[Live Application – Try It Here](https://ai-resume-job-matcher-i674epjysdfuz8vhpmbyrb.streamlit.app/)**

An AI-powered resume analysis and job matching application built with Python, Streamlit, NLP, and Sentence Transformers.

The application analyzes PDF resumes, compares them with job descriptions, identifies matching and missing skills, and ranks suitable job roles using semantic similarity.

## Features

- **PDF Resume Parsing:** Extracts text from uploaded PDF resumes using PyMuPDF.
- **AI Resume Matching:** Uses Sentence Transformers to calculate semantic similarity between resumes and job descriptions.
- **Skill Gap Analysis:** Identifies matched and missing skills using a predefined skill dictionary.
- **Multiple Job Matching:** Compares a resume against multiple job roles and ranks them by similarity.
- **PDF Report Generation:** Generates a downloadable resume analysis report.
- **Interactive Interface:** Provides an easy-to-use interface with Streamlit.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Pre-trained NLP model |
| Scikit-learn | Cosine similarity |
| PyMuPDF | PDF text extraction and report generation |
| NumPy | Numerical operations |

## Project Structure

```text
AI-Resume-Job-Matcher/
│
├── app.py
├── resume_parser.py
├── matcher.py
├── report_generator.py
├── test_parser.py
├── test_matcher.py
├── test_skills.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── uploads/
│   └── .gitkeep
│
├── models/
│   └── .gitkeep
│
└── screenshots/
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/tejavasavialugu13/AI-Resume-Job-Matcher.git
cd AI-Resume-Job-Matcher
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the environment

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## How to Use

1. Open the application.
2. Upload a PDF resume.
3. Optionally paste a specific job description.
4. Click **Analyze Resume**.
5. View the ranked job recommendations.
6. Review matched and missing skills when a specific job description is provided.
7. Download the PDF analysis report.

## AI Model

This project uses the pre-trained Sentence Transformer:

`sentence-transformers/all-MiniLM-L6-v2`

The model converts resume and job description text into numerical embeddings.

Cosine similarity is then used to measure semantic similarity between the embeddings.

The first model execution may download model files from Hugging Face.

## Current Job Roles

- Python Developer
- Data Analyst
- Machine Learning Engineer
- Web Developer

## Limitations

- Skill extraction uses a predefined dictionary and may not recognize every skill or equivalent phrase.
- Scanned PDFs without readable text are not supported by the current parser.
- Semantic similarity is not a hiring probability or a guarantee of job eligibility.
- Job descriptions are currently predefined for multiple-job matching.
- The project is an educational prototype and should not be used as the sole basis for recruitment decisions.

## Future Improvements

- OCR support for scanned resumes.
- Dynamic job description collection.
- More advanced skill extraction using NLP.
- Resume improvement recommendations.
- User authentication and analysis history.
- Deployment as a public web application.

## Author

**Teja Vasavi Alugu**

B.Tech — Computer Science and Engineering (AI & ML)

## License

This project is available under the MIT License.
