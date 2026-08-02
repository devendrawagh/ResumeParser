import docx
import logging

logger = logging.getLogger(__name__)

def extract_docx_text(filepath):
    """
    Extracts text from paragraphs and tables within a DOCX file.
    """
    text = ""
    try:
        doc = docx.Document(filepath)
        
        # Extract paragraph text
        for para in doc.paragraphs:
            text += para.text + "\n"
            
        # Extract table text (often used for formatting in resumes)
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + " "
                text += "\n"
                
        if not text.strip():
            logger.warning(f"No readable text found in {filepath}.")
            
        return text.strip()
    except Exception as e:
        logger.error(f"Failed to read DOCX {filepath}: {e}")
        raise e