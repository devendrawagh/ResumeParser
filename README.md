# 📄 Enterprise AI Resume Parser & ATS Data Extraction Engine

An enterprise-grade, automated Applicant Tracking System (ATS) data extraction pipeline powered by **Google Gemini LLM**. 

This application automatically ingests candidate resumes in multiple document formats (**PDF**, **DOCX**, **TXT**), routes them through format-specific extractors, processes the document text using a strict schema-locked Gemini extraction prompt, and outputs structured candidate profiles into an append-only master database (`data/output/resume_database.csv`).

---

## 🌟 Key Features

* **📊 37-Field Enterprise ATS Schema**: Extracts identity, contact information, digital profile links, work authorization, 3-company work history breakdown, categorized skills, education, certifications, and recruiter recommendation ratings.
* **🏢 Structured 3-Company Work History Breakdown**: Captures company names, job titles, employment durations, and key achievements for up to 3 recent positions in discrete database columns.
* **🛡️ Strict Schema Lock & Validation**: Guarantees CSV structural integrity and prevents silent data corruption or LLM hallucination using automated schema validation rules.
* **⚡ Multi-Format Document Extraction**: Native text extraction support for `.pdf` (PyMuPDF), `.docx` (python-docx), and plain text `.txt` files.
* **🔁 Automatic Deduplication**: Prevents duplicate candidate entries in your database by checking Email and Phone numbers against existing database records.
* **🚦 Rate Limit Resilience & Model Fallback**: Built-in exponential retry loops and fallback logic for Google Gemini API quota limits (`gemini-2.0-flash` -> `gemini-2.0-flash-lite`).
* **📁 Failure Quarantining**: Automatically moves corrupted or unparseable resume files to `data/failed/` alongside an explicit error traceback log.
* **📊 Data Completeness Scoring**: Calculates a data quality score (0–100%) for each processed candidate.

---

## 📁 Repository Structure

```text
ResumeParser/
├── config/
│   └── config.py             # Central application configuration & paths
├── data/
│   ├── resumes/              # Place pending resume files (.pdf, .docx, .txt) here
│   ├── output/               # Master output CSV database (resume_database.csv)
│   └── failed/               # Quarantined failing files & error tracebacks
├── logs/                     # Historical run logs & batch metrics (run_history.csv)
├── prompts/
│   └── ats_resume_parser_v1.txt # Master ATS extraction prompt
├── schemas/
│   └── csv_schema.txt        # Schema lock definition file (37 columns)
├── scripts/
│   └── run_parser.sh         # Shell script execution entrypoint
├── src/
│   ├── database/             # Database repository & row append logic
│   ├── extractors/           # PDF, DOCX, and TXT format extractors
│   ├── file_manager/         # File renaming, duplicate handling & quarantining
│   ├── gemini/               # Official google.genai Client & LLM caller
│   ├── processors/           # Schema validator, duplicate detector & quality scorer
│   ├── utils/                # Logging setup
│   └── main.py               # Main ETL pipeline execution script
├── tests/                    # Automated Pytest test suite
│   ├── test_csv_validator.py
│   ├── test_duplicate_detector.py
│   └── test_extractors.py
├── .env.example              # Environment variable template
├── .gitignore                # Version control ignore rules
├── README.md                 # Project documentation
└── requirements.txt          # Python dependencies
```

---

## 🚀 Quick Start Guide

### 1. Prerequisites
- **Python 3.10+** installed on your system.
- A **Google Gemini API Key** (Get your free key at [Google AI Studio](https://aistudio.google.com/)).

### 2. Clone the Repository
```bash
git clone https://github.com/your-username/ResumeParser.git
cd ResumeParser
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy the `.env.example` file to create your local `.env` configuration:

```bash
cp .env.example .env
```

Open `.env` and insert your Gemini API Key:
```env
GEMINI_API_KEY="your_actual_gemini_api_key_here"
```

---

## 🎯 How to Use

### Step 1: Add Resumes to Process
Place your candidate resumes (`.pdf`, `.docx`, or `.txt`) into the `data/resumes/` folder.

*(Sample dummy resumes `sample_resume_john_doe.txt` and `sample_resume_jane_smith.txt` are included out of the box for testing).*

### Step 2: Run the Parser

Run using Python directly:
```bash
python src/main.py
```

Or run via the shell script:
```bash
./scripts/run_parser.sh
```

### Step 3: Inspect Processed Candidate Data
- Successfully processed resumes are renamed with an `_analyzed` suffix in `data/resumes/`.
- Candidate profiles are appended as new rows in **`data/output/resume_database.csv`**.
- Execution history is recorded in **`logs/run_history.csv`**.

---

## 📋 Extracted Database Schema (37 Columns)

| Field Category | Columns |
| :--- | :--- |
| **Personal & Contact** | `Candidate_Name`, `First_Name`, `Last_Name`, `Email`, `Phone`, `Current_Location` |
| **Links & Work Status** | `LinkedIn_URL`, `GitHub_URL`, `Portfolio_Website_URL`, `Work_Authorization_Status` |
| **Executive Profile** | `Current_Job_Title`, `Target_Job_Title`, `Total_Years_Experience`, `Executive_Summary_Bio` |
| **Role 1 (Most Recent)** | `Company_1_Name`, `Company_1_Title`, `Company_1_Duration`, `Company_1_Highlights` |
| **Role 2 (Previous)** | `Company_2_Name`, `Company_2_Title`, `Company_2_Duration`, `Company_2_Highlights` |
| **Role 3 (Prior)** | `Company_3_Name`, `Company_3_Title`, `Company_3_Duration`, `Company_3_Highlights` |
| **Skills & Domains** | `Primary_Technical_Skills`, `Tools_And_Technologies`, `Soft_Skills`, `Domain_Expertise` |
| **Education & Credentials** | `Highest_Degree_Level`, `Education_History`, `Professional_Certifications`, `Publications_And_Patents` |
| **Recruiter Insights** | `Languages_Spoken`, `Notice_Period_Availability`, `Overall_Recruiter_Recommendation` |
| **Post-Processing System** | `Resume_ID`, `Resume_File_Name`, `Data_Completeness_Score` |

*(Note: If a candidate has fewer than 3 companies or missing fields, those columns are cleanly left blank (`""`) without hallucinating data).*

---

## 🧪 Running Automated Tests

To execute the Pytest suite and verify schema validation, duplicate detection, and extractors:

```bash
python -m pytest
```

---

## 📜 License

This project is open-source under the **MIT License**. Feel free to use, modify, and distribute for personal or commercial projects.