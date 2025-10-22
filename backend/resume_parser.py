# backend/resume_parser.py
import re
import json
import os

# Load all skills from job_roles.json dynamically
JOB_FILE = os.path.join(os.path.dirname(__file__), "data", "job_roles.json")
with open(JOB_FILE, "r") as f:
    JOB_ROLES = json.load(f)

# Flatten all required skills across all roles
SKILLS_DB = list({skill for job in JOB_ROLES for skill in job.get("required_skills", [])})

def extract_skills(text):
    text = text.lower()
    found_skills = []
    for skill in SKILLS_DB:
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text):
            found_skills.append(skill)
    return found_skills
