import logging
import pandas as pd

logger = logging.getLogger(__name__)

def calculate_completeness(df):
    """
    Calculates a data completeness score based on the presence of critical fields.
    """
    important_fields = [
        "Candidate_Name",
        "Email",
        "Phone",
        "Current_Job_Title",
        "Total_Years_Experience",
        "Company_1_Name",
        "Primary_Technical_Skills",
        "Highest_Degree_Level",
        "Education_History"
    ]
    
    found = 0
    try:
        for field in important_fields:
            if field in df.columns:
                value = str(df.iloc[0][field]).strip()
                if value.lower() not in ["null", "nan", "", "none"]:
                    found += 1
                    
        score = int((found / len(important_fields)) * 100)
        df["Data_Completeness_Score"] = score
        return df
    except Exception as e:
        logger.error(f"Failed to calculate completeness score: {e}")
        # Default to 0 if scoring fails, but don't break the pipeline
        df["Data_Completeness_Score"] = 0
        return df