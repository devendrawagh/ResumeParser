import sys
import os
import pytest

# Ensure src directory is in python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from processors.csv_validator import validate_csv

HEADERS = (
    "Candidate_Name,First_Name,Last_Name,Email,Phone,Current_Location,LinkedIn_URL,"
    "GitHub_URL,Portfolio_Website_URL,Work_Authorization_Status,Current_Job_Title,"
    "Target_Job_Title,Total_Years_Experience,Executive_Summary_Bio,Company_1_Name,"
    "Company_1_Title,Company_1_Duration,Company_1_Highlights,Company_2_Name,"
    "Company_2_Title,Company_2_Duration,Company_2_Highlights,Company_3_Name,"
    "Company_3_Title,Company_3_Duration,Company_3_Highlights,Primary_Technical_Skills,"
    "Tools_And_Technologies,Soft_Skills,Domain_Expertise,Highest_Degree_Level,"
    "Education_History,Professional_Certifications,Publications_And_Patents,"
    "Languages_Spoken,Notice_Period_Availability,Overall_Recruiter_Recommendation"
)

VALUES = (
    "\"John Doe\",\"John\",\"Doe\",\"john@example.com\",\"123-456-7890\",\"New York\","
    "\"linkedin.com/in/johndoe\",\"github.com/johndoe\",\"portfolio.dev\",\"US Citizen\","
    "\"Senior Engineer\",\"Lead Engineer\",\"8\",\"Experienced tech lead.\",\"Acme Corp\","
    "\"Senior Engineer\",\"2021-Present\",\"Built scalability features\",\"Beta Inc\","
    "\"Software Engineer\",\"2018-2021\",\"Maintained core services\",\"\",\"\",\"\",\"\","
    "\"Python; SQL; Go\",\"Docker; Kubernetes; AWS\",\"Leadership; Problem Solving\","
    "\"SaaS; Cloud Infrastructure\",\"Master's\",\"MS CS NYU\",\"AWS Architect; PMP\",\"\","
    "\"English (Native); Spanish (Conversational)\",\"2 Weeks\",\"Strong Hire\""
)

EMPTY_NAME_VALUES = (
    "\"\",\"John\",\"Doe\",\"john@example.com\",\"123-456-7890\",\"New York\","
    "\"linkedin.com/in/johndoe\",\"github.com/johndoe\",\"portfolio.dev\",\"US Citizen\","
    "\"Senior Engineer\",\"Lead Engineer\",\"8\",\"Experienced tech lead.\",\"Acme Corp\","
    "\"Senior Engineer\",\"2021-Present\",\"Built scalability features\",\"Beta Inc\","
    "\"Software Engineer\",\"2018-2021\",\"Maintained core services\",\"\",\"\",\"\",\"\","
    "\"Python; SQL; Go\",\"Docker; Kubernetes; AWS\",\"Leadership; Problem Solving\","
    "\"SaaS; Cloud Infrastructure\",\"Master's\",\"MS CS NYU\",\"AWS Architect; PMP\",\"\","
    "\"English (Native); Spanish (Conversational)\",\"2 Weeks\",\"Strong Hire\""
)

VALID_CSV = f"{HEADERS}\n{VALUES}"
MISSING_HEADER_CSV = "Candidate_Name,First_Name,Last_Name,Email\n\"John Doe\",\"John\",\"Doe\",\"john@example.com\""
EMPTY_NAME_CSV = f"{HEADERS}\n{EMPTY_NAME_VALUES}"

def test_validate_csv_success():
    assert validate_csv(VALID_CSV) is True

def test_validate_csv_missing_headers():
    assert validate_csv(MISSING_HEADER_CSV) is False

def test_validate_csv_empty_candidate_name():
    assert validate_csv(EMPTY_NAME_CSV) is False
