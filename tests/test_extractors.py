import sys
import os
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from processors.resume_processor import extract_text_by_extension

def test_extract_txt_text(tmp_path):
    txt_file = tmp_path / "sample.txt"
    txt_file.write_text("Devendra Wagh Resume Text", encoding="utf-8")
    
    extracted = extract_text_by_extension(str(txt_file))
    assert "Devendra Wagh Resume Text" in extracted

def test_unsupported_extension(tmp_path):
    bad_file = tmp_path / "sample.xyz"
    bad_file.write_text("Test content", encoding="utf-8")
    
    with pytest.raises(ValueError, match="Unsupported file extension"):
        extract_text_by_extension(str(bad_file))
