import sys
import os
import pytest
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from processors.duplicate_detector import check_duplicate
from config.config import CONFIG

NEW_CANDIDATE_CSV = (
    "Candidate_Name,Email,Phone\n"
    "\"Jane Smith\",\"jane.smith@example.com\",\"987-654-3210\""
)

def test_check_duplicate_no_database(tmp_path, monkeypatch):
    test_db = tmp_path / "test_output.csv"
    monkeypatch.setitem(CONFIG, "output_csv", str(test_db))
    
    # Should be False when DB file doesn't exist
    assert check_duplicate(NEW_CANDIDATE_CSV) is False

def test_check_duplicate_matching_email(tmp_path, monkeypatch):
    test_db = tmp_path / "test_output.csv"
    existing_df = pd.DataFrame([{
        "Candidate_Name": "Jane Smith",
        "Email": "jane.smith@example.com",
        "Phone": "000-000-0000"
    }])
    existing_df.to_csv(test_db, index=False)
    monkeypatch.setitem(CONFIG, "output_csv", str(test_db))
    
    assert check_duplicate(NEW_CANDIDATE_CSV) is True
