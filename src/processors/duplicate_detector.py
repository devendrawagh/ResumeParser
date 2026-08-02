import io
import os
import pandas as pd
import logging
from config.config import CONFIG

logger = logging.getLogger(__name__)

def check_duplicate(new_csv_text):
    """
    Checks if the candidate already exists in the master database based on Email or Phone.
    Returns True if a duplicate is found, False otherwise.
    """
    output_file = CONFIG["output_csv"]
    
    if not os.path.exists(output_file):
        return False
        
    try:
        new_df = pd.read_csv(io.StringIO(new_csv_text))
        existing_df = pd.read_csv(output_file)
        
        new_email = str(new_df.iloc[0].get("Email", "")).strip().lower()
        new_phone = str(new_df.iloc[0].get("Phone", "")).strip()
        
        if not new_email and not new_phone:
            logger.warning("No email or phone found to perform duplicate check.")
            return False

        # Check for existing email
        if new_email and new_email not in ["nan", "null", "none"]:
            if "Email" in existing_df.columns:
                existing_emails = existing_df["Email"].astype(str).str.strip().str.lower().values
                if new_email in existing_emails:
                    return True
                
        # Check for existing phone
        if new_phone and new_phone not in ["nan", "null", "none"]:
            if "Phone" in existing_df.columns:
                existing_phones = existing_df["Phone"].astype(str).str.strip().values
                if new_phone in existing_phones:
                    return True
                
        return False
    except Exception as e:
        logger.error(f"Error during duplicate detection: {e}")
        return False