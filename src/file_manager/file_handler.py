import os
import shutil
import logging
from config.config import CONFIG

logger = logging.getLogger(__name__)

def rename_analyzed_file(filepath):
    """Appends the analyzed suffix to prevent reprocessing."""
    directory, filename = os.path.split(filepath)
    name, ext = os.path.splitext(filename)
    new_name = f"{name}{CONFIG['rename_suffix']}{ext}"
    new_path = os.path.join(directory, new_name)
    
    os.rename(filepath, new_path)
    logger.info(f"Renamed: {new_name}")

def rename_duplicate(filepath):
    """Appends the duplicate suffix for skipped files."""
    directory, filename = os.path.split(filepath)
    name, ext = os.path.splitext(filename)
    new_name = f"{name}{CONFIG['duplicate_suffix']}{ext}"
    new_path = os.path.join(directory, new_name)
    
    os.rename(filepath, new_path)
    logger.info(f"Renamed duplicate: {new_name}")

def move_failed_resume(filepath, exception_details):
    """Moves failing files to a dedicated folder for manual review."""
    filename = os.path.basename(filepath)
    failed_folder = CONFIG["failed_folder"]
    os.makedirs(failed_folder, exist_ok=True)
    
    new_path = os.path.join(failed_folder, filename)
    shutil.move(filepath, new_path)
    
    # Write error log next to the file
    error_log_path = os.path.join(failed_folder, f"{filename}_error.txt")
    with open(error_log_path, "w") as f:
        f.write(str(exception_details))
        
    logger.error(f"Moved {filename} to failed folder.")