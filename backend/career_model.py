import json
import os

JOB_FILE = os.path.join(os.path.dirname(__file__), "data", "job_roles.json")

with open(JOB_FILE, "r") as f:
    JOB_ROLES = json.load(f)

def recommend_jobs(user_skills):
    recommendations = []
    for job in JOB_ROLES:
        matched = list(set(job.get("required_skills", [])) & set(user_skills))
        recommendations.append({
            "role": job.get("role", "N/A"),
            "avg_salary": float(job.get("avg_salary", 0)),
            "industry_growth": float(job.get("industry_growth", 0)),
            "matched_skills": matched
        })

    recommendations = sorted(
        recommendations,
        key=lambda x: (len(x["matched_skills"]), x["industry_growth"], x["avg_salary"]),
        reverse=True
    )
    return recommendations
