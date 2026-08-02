import logging

logger = logging.getLogger(__name__)

def extract_txt_text(filepath):
    """
    Extracts plain text from a .txt file.
    """
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
            
        return text.strip()
    except Exception as e:
        logger.error(f"Failed to read TXT {filepath}: {e}")
        raise e