import logging

logger = logging.getLogger(__name__)

def clean_csv_response(raw_response):
    """
    Removes Markdown formatting and empty lines from the Gemini output.
    """
    try:
        cleaned_lines = []
        lines = raw_response.split('\n')
        
        for line in lines:
            # Skip markdown code block markers
            if line.strip().startswith('```'):
                continue
            # Skip empty lines
            if not line.strip():
                continue
            cleaned_lines.append(line)
            
        return "\n".join(cleaned_lines)
    except Exception as e:
        logger.error(f"Failed to clean CSV response: {e}")
        raise e