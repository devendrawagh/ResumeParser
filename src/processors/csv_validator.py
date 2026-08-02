import io
import pandas as pd
import logging
from config.config import CONFIG

logger = logging.getLogger(__name__)

def load_expected_schema():
    """Loads the expected column headers from the schema lock file."""
    try:
        with open(CONFIG["schema_file"], "r", encoding="utf-8") as f:
            columns = [line.strip() for line in f.readlines() if line.strip()]
        return columns
    except Exception as e:
        logger.error(f"Failed to load schema file: {e}")
        raise e

def validate_csv(csv_text):
    """
    Validates that the Gemini output matches the expected database schema.
    """
    try:
        expected_columns = load_expected_schema()
        df = pd.read_csv(io.StringIO(csv_text))
        actual_columns = list(df.columns)
        
        missing_columns = list(set(expected_columns) - set(actual_columns))
        
        if missing_columns:
            logger.error(f"Missing columns: {missing_columns}")
            return False
            
        if len(df) != 1:
            logger.error(f"Expected exactly one candidate row, found {len(df)}")
            return False
            
        if "Candidate_Name" in df.columns and (pd.isna(df.iloc[0]["Candidate_Name"]) or not str(df.iloc[0]["Candidate_Name"]).strip()):
             logger.error("Candidate name missing")
             return False
             
        return True
    except Exception as e:
        logger.error(f"Schema validation failed: {e}")
        return False