import os
import sys
import io
import time
import pandas as pd
import logging

# Ensure src directory is in Python path for flexible invocation
SYS_SRC_PATH = os.path.dirname(os.path.abspath(__file__))
if SYS_SRC_PATH not in sys.path:
    sys.path.insert(0, SYS_SRC_PATH)

ROOT_PATH = os.path.abspath(os.path.join(SYS_SRC_PATH, ".."))
if ROOT_PATH not in sys.path:
    sys.path.insert(0, ROOT_PATH)

from config.config import CONFIG
from processors.resume_processor import extract_text_by_extension
from gemini.gemini_client import analyze_resume_with_gemini
from processors.csv_cleaner import clean_csv_response
from processors.csv_validator import validate_csv
from processors.duplicate_detector import check_duplicate
from processors.data_quality import calculate_completeness
from database.csv_repository import append_to_database, assign_resume_id
from file_manager.file_handler import (
    rename_analyzed_file,
    rename_duplicate,
    move_failed_resume
)

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)

def add_source_filename(csv_text, filename):
    """Adds Resume_File_Name column to candidate CSV record."""
    df = pd.read_csv(io.StringIO(csv_text))
    df["Resume_File_Name"] = filename
    return df.to_csv(index=False)

def write_run_history(processed, success, duplicate, failed):
    """Logs batch run summary metrics to CSV history."""
    log_dir = os.path.join(ROOT_PATH, "logs")
    os.makedirs(log_dir, exist_ok=True)
    history_file = os.path.join(log_dir, "run_history.csv")
    
    row = {
        "Date": time.strftime("%Y-%m-%d %H:%M:%S"),
        "Processed": processed,
        "Success": success,
        "Duplicate": duplicate,
        "Failed": failed
    }
    df = pd.DataFrame([row])
    if os.path.exists(history_file):
        old = pd.read_csv(history_file)
        df = pd.concat([old, df], ignore_index=True)
    df.to_csv(history_file, index=False)

def get_pending_resumes():
    """Fetches candidate resumes eligible for processing."""
    folder = CONFIG["resume_folder"]
    resumes = []
    
    if not os.path.exists(folder):
        os.makedirs(folder, exist_ok=True)
        return resumes
        
    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)
        if not os.path.isfile(filepath):
            continue
        name, ext = os.path.splitext(filename)
        ext = ext.lower()
        
        if ext not in CONFIG["supported_extensions"]:
            continue
        if CONFIG["rename_suffix"] in name:
            continue
        if CONFIG["duplicate_suffix"] in name:
            continue
            
        resumes.append(filepath)
    return resumes

def process_resume(filepath):
    """Executes full ETL pipeline for a single resume file."""
    filename = os.path.basename(filepath)
    logger.info(f"Processing resume: {filename}")
    
    try:
        # 1. Text Extraction based on file extension (.pdf, .docx, .txt)
        resume_text = extract_text_by_extension(filepath)
        if not resume_text or not resume_text.strip():
            raise ValueError(f"No extractable text found in {filename}")
            
        # 2. Structured Extraction via Gemini API
        raw_result = analyze_resume_with_gemini(resume_text)
        clean_csv = clean_csv_response(raw_result)

        # 3. CSV Schema Validation
        if not validate_csv(clean_csv):
            raise ValueError("CSV response failed schema validation rules")
            
        logger.info("CSV validation successful")

        # 4. Duplicate Check
        if check_duplicate(clean_csv):
            logger.warning(f"Duplicate candidate detected for file {filename}")
            rename_duplicate(filepath)
            return "duplicate"
            
        # 5. Enrichment & Database Persistence
        clean_csv_with_file = add_source_filename(clean_csv, filename)
        final_df = pd.read_csv(io.StringIO(clean_csv_with_file))
        final_df = assign_resume_id(final_df)
        final_df = calculate_completeness(final_df)
        
        append_to_database(final_df.to_csv(index=False))
        rename_analyzed_file(filepath)
        
        return "success"
        
    except Exception as e:
        logger.exception(f"Failed processing {filename}: {e}")
        move_failed_resume(filepath, e)
        return "failed"

def main():
    logger.info("Resume Parser Pipeline Started")
    resumes = get_pending_resumes()
    total_found = len(resumes)
    
    logger.info(f"Pending resumes found: {total_found}")
    
    if total_found == 0:
        logger.info("No pending resumes to process.")
        return
        
    resumes_to_process = resumes[:CONFIG["max_resume_per_run"]]
    
    success = 0
    duplicate = 0
    failed = 0
    
    for resume in resumes_to_process:
        result = process_resume(resume)
        if result == "success":
            success += 1
        elif result == "duplicate":
            duplicate += 1
        elif result == "failed":
            failed += 1
            
        time.sleep(1)
        
    logger.info("================ RUN SUMMARY ================")
    logger.info(f"Total found: {total_found}")
    logger.info(f"Processed: {len(resumes_to_process)}")
    logger.info(f"Successful: {success}")
    logger.info(f"Duplicates: {duplicate}")
    logger.info(f"Failed: {failed}")
    logger.info("=============================================")
    
    write_run_history(len(resumes_to_process), success, duplicate, failed)

if __name__ == "__main__":
    main()