import io
import os
import pandas as pd
import logging
from config.config import CONFIG

logger = logging.getLogger(__name__)

def assign_resume_id(df):
    """Assigns sequential Resume_ID to candidate entry."""
    output_file = CONFIG["output_csv"]
    if os.path.exists(output_file):
        existing = pd.read_csv(output_file)
        if "Resume_ID" in existing.columns and not existing["Resume_ID"].empty:
            next_id = int(existing["Resume_ID"].max()) + 1
        else:
            next_id = 1
    else:
        next_id = 1
    df["Resume_ID"] = next_id
    return df

def append_to_database(csv_text):
    """
    Appends the finalized, single-row candidate dataframe to the master ATS database.
    """
    output_file = CONFIG["output_csv"]
    
    try:
        new_df = pd.read_csv(io.StringIO(csv_text))
        
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        
        if os.path.exists(output_file):
            existing_df = pd.read_csv(output_file)
            combined_df = pd.concat([existing_df, new_df], ignore_index=True)
            combined_df.to_csv(output_file, index=False)
            logger.info("Candidate appended to existing database.")
        else:
            new_df.to_csv(output_file, index=False)
            logger.info("New database created and candidate inserted.")
            
        return True
    except Exception as e:
        logger.error(f"Failed to append to database: {e}")
        raise e