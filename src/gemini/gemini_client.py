import os
import logging
import re
import time
from google import genai
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

def load_master_prompt():
    prompt_path = os.path.join(os.path.dirname(__file__), "..", "..", "prompts", "ats_resume_parser_v1.txt")
    with open(prompt_path, "r", encoding="utf-8") as f:
        return f.read()

def clean_llm_output(raw_text):
    debug_path = os.path.join(os.path.dirname(__file__), "..", "..", "data", "failed", "debug_payload.txt")
    os.makedirs(os.path.dirname(debug_path), exist_ok=True)
    with open(debug_path, "w", encoding="utf-8") as f:
        f.write("========== RAW GEMINI PAYLOAD ==========\n")
        f.write(raw_text)
        f.write("\n========================================\n")

    match = re.search(r'```(?:csv)?\s*(.*?)\s*```', raw_text, re.DOTALL | re.IGNORECASE)
    if match:
        clean_text = match.group(1)
    else:
        clean_text = raw_text

    return clean_text.strip()

def analyze_resume_with_gemini(resume_text, max_retries=3, backoff_seconds=15):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is not set")

    client = genai.Client(api_key=api_key)
    master_prompt = load_master_prompt()
    full_prompt = f"{master_prompt}\n\nRESUME TEXT TO PROCESS:\n{resume_text}"

    candidate_models = ['gemini-2.0-flash-lite', 'gemini-2.0-flash']

    for model_name in candidate_models:
        for attempt in range(1, max_retries + 1):
            try:
                logger.info(f"Invoking Gemini model: {model_name} (Attempt {attempt}/{max_retries})")
                response = client.models.generate_content(
                    model=model_name,
                    contents=full_prompt,
                )
                return clean_llm_output(response.text)
            except Exception as e:
                err_msg = str(e)
                if "RESOURCE_EXHAUSTED" in err_msg or "429" in err_msg:
                    logger.warning(f"Model {model_name} hit rate limit 429. Sleeping {backoff_seconds}s before retry {attempt}/{max_retries}...")
                    if attempt < max_retries:
                        time.sleep(backoff_seconds)
                        continue
                logger.error(f"Gemini model {model_name} failed: {e}")
                break

    raise RuntimeError("All Gemini models hit rate limits. Please wait 1 minute for rate limit window reset.")
