import fitz  # PyMuPDF
import logging

logger = logging.getLogger(__name__)

def extract_resume_text(filepath):
    """
    Extracts plain text from a PDF document.
    """
    text = ""
    try:
        with fitz.open(filepath) as doc:
            for page in doc:
                text += page.get_text("text") + "\n"
        
        if not text.strip():
            logger.warning(f"No readable text found in {filepath}. OCR may be required.")
            
        return text.strip()
    except Exception as e:
        logger.error(f"Failed to read PDF {filepath}: {e}")
        raise e