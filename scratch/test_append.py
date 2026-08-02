import os
import sys

SYS_SRC_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
if SYS_SRC_PATH not in sys.path:
    sys.path.insert(0, SYS_SRC_PATH)

ROOT_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_PATH not in sys.path:
    sys.path.insert(0, ROOT_PATH)

import pandas as pd
import io
from database.csv_repository import append_to_database, assign_resume_id
from processors.data_quality import calculate_completeness
from config.config import CONFIG

# Sample candidate 1 CSV with 37 headers
CANDIDATE_1_CSV = (
    "Candidate_Name,First_Name,Last_Name,Email,Phone,Current_Location,LinkedIn_URL,"
    "GitHub_URL,Portfolio_Website_URL,Work_Authorization_Status,Current_Job_Title,"
    "Target_Job_Title,Total_Years_Experience,Executive_Summary_Bio,Company_1_Name,"
    "Company_1_Title,Company_1_Duration,Company_1_Highlights,Company_2_Name,"
    "Company_2_Title,Company_2_Duration,Company_2_Highlights,Company_3_Name,"
    "Company_3_Title,Company_3_Duration,Company_3_Highlights,Primary_Technical_Skills,"
    "Tools_And_Technologies,Soft_Skills,Domain_Expertise,Highest_Degree_Level,"
    "Education_History,Professional_Certifications,Publications_And_Patents,"
    "Languages_Spoken,Notice_Period_Availability,Overall_Recruiter_Recommendation\n"
    "\"Devendra Wagh\",\"Devendra\",\"Wagh\",\"devendra@example.com\",\"+1-555-0199\",\"San Francisco, CA\","
    "\"linkedin.com/in/devendrawagh\",\"github.com/devendrawagh\",\"devendrawagh.dev\",\"US Citizen\","
    "\"Lead Project Manager\",\"Engineering Director\",\"8\",\"Experienced tech project manager.\",\"Tech Corp\","
    "\"Lead Project Manager\",\"2022-Present\",\"Managed 12 engineers in building microservices.\",\"Innovate LLC\","
    "\"Senior Engineer\",\"2019-2022\",\"Developed Python backends.\",\"StartUp Inc\","
    "\"Software Engineer\",\"2016-2019\",\"Created RESTful APIs.\","
    "\"Python; SQL; Docker; Kubernetes; AWS\",\"Git; CI/CD; JIRA\",\"Agile; Team Leadership\","
    "\"FinTech; Cloud Architecture\",\"Master's\",\"MS CS Stanford University\",\"AWS Solutions Architect; PMP\",\"\","
    "\"English; Hindi\",\"Immediate\",\"Strong Hire\""
)

# Sample candidate 2 CSV (with Company_2 and Company_3 as blank/null)
CANDIDATE_2_CSV = (
    "Candidate_Name,First_Name,Last_Name,Email,Phone,Current_Location,LinkedIn_URL,"
    "GitHub_URL,Portfolio_Website_URL,Work_Authorization_Status,Current_Job_Title,"
    "Target_Job_Title,Total_Years_Experience,Executive_Summary_Bio,Company_1_Name,"
    "Company_1_Title,Company_1_Duration,Company_1_Highlights,Company_2_Name,"
    "Company_2_Title,Company_2_Duration,Company_2_Highlights,Company_3_Name,"
    "Company_3_Title,Company_3_Duration,Company_3_Highlights,Primary_Technical_Skills,"
    "Tools_And_Technologies,Soft_Skills,Domain_Expertise,Highest_Degree_Level,"
    "Education_History,Professional_Certifications,Publications_And_Patents,"
    "Languages_Spoken,Notice_Period_Availability,Overall_Recruiter_Recommendation\n"
    "\"Jane Smith\",\"Jane\",\"Smith\",\"jane.smith@example.com\",\"+1-555-0200\",\"Austin, TX\","
    "\"linkedin.com/in/janesmith\",\"\",\"\",\"Green Card\","
    "\"Senior Frontend Developer\",\"Lead Frontend Developer\",\"5\",\"Frontend specialist in React and TypeScript.\",\"DesignLabs\","
    "\"Senior Frontend Developer\",\"2021-Present\",\"Built high performance Web UI dashboard.\",\"\","
    "\"\",\"\",\"\",\"\","
    "\"\",\"\",\"\",\"\","
    "\"React; TypeScript; JavaScript; CSS3\",\"Vite; Tailwind; Jest\",\"UI Design; Communication\","
    "\"E-commerce; Web Apps\",\"Bachelor's\",\"BS CS UT Austin\",\"AWS Certified Developer\",\"\","
    "\"English\",\"2 Weeks\",\"Strong Hire\""
)

def run_test():
    output_file = CONFIG["output_csv"]
    print(f"Target Output Database File Path: {output_file}")
    
    # Process Candidate 1
    df1 = pd.read_csv(io.StringIO(CANDIDATE_1_CSV))
    df1["Resume_File_Name"] = "Candidate_Alpha.txt"
    df1 = assign_resume_id(df1)
    df1 = calculate_completeness(df1)
    append_to_database(df1.to_csv(index=False))
    print("[SUCCESS] Candidate 1 appended.")

    # Process Candidate 2
    df2 = pd.read_csv(io.StringIO(CANDIDATE_2_CSV))
    df2["Resume_File_Name"] = "Candidate_Beta.txt"
    df2 = assign_resume_id(df2)
    df2 = calculate_completeness(df2)
    append_to_database(df2.to_csv(index=False))
    print("[SUCCESS] Candidate 2 appended.")

    # Verification
    final_db = pd.read_csv(output_file)
    print(f"\nFinal Database Total Candidate Rows: {len(final_db)}")
    print(f"Assigned Resume_IDs: {final_db['Resume_ID'].tolist()}")
    print(f"Candidate Names: {final_db['Candidate_Name'].tolist()}")

if __name__ == "__main__":
    run_test()
