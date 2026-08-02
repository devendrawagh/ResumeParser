import os
import logging
from extractors.pdf_extractor import extract_resume_text as extract_pdf
from extractors.docx_extractor import extract_docx_text
from extractors.txt_extractor import extract_txt_text

logger = logging.getLogger(__name__)

def extract_text_by_extension(filepath):
    """
    Routes the file to the appropriate text extractor based on file extension.
    """
    _, ext = os.path.splitext(filepath)
    ext = ext.lower()
    
    if ext == ".pdf":
        return extract_pdf(filepath)
    elif ext == ".docx":
        return extract_docx_text(filepath)
    elif ext == ".txt":
        return extract_txt_text(filepath)
    else:
        raise ValueError(f"Unsupported file extension: {ext}")