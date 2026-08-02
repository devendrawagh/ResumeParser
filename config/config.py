import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

CONFIG = {
    "resume_folder": os.path.join(BASE_DIR, "data", "resumes"),
    "failed_folder": os.path.join(BASE_DIR, "data", "failed"),
    "output_csv": os.path.join(BASE_DIR, "data", "output", "resume_database.csv"),
    "schema_file": os.path.join(BASE_DIR, "schemas", "csv_schema.txt"),
    "supported_extensions": [".pdf", ".docx", ".txt"],
    "rename_suffix": "_analyzed",
    "duplicate_suffix": "_duplicate",
    "max_resume_per_run": 50, # Scaled for production
}