import sys
import os

# Ensure the src directory is in the Python path
sys.path.append(os.path.abspath('src'))
from gemini.gemini_client import analyze_resume_with_gemini

print("--- Initiating Isolated Gemini Integration Test ---")
try:
    sample_text = "Devendra Wagh | Technical Project Manager | Email: devendra@example.com | Skills: Python, Agile, Kubernetes"
    print("Calling Gemini API...")
    
    result = analyze_resume_with_gemini(sample_text)
    
    print("\n[SUCCESS] API Call Completed. Returned Payload:")
    print("--------------------------------------------------")
    print(result)
    print("--------------------------------------------------")
    
    if os.path.exists("data/failed/debug_payload.txt"):
        print("\n[SUCCESS] Debug file successfully written to disk.")
    else:
        print("\n[WARNING] Debug file was NOT created.")
        
except Exception as e:
    print(f"\n[FATAL ERROR] {e}")
