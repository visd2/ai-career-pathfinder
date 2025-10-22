from flask import Flask, request, jsonify
from career_model import recommend_jobs
from resume_parser import extract_skills
import os
import pdfplumber

app = Flask(__name__)
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return "AI Career Pathfinder API is running!"

@app.route("/upload_resume", methods=["POST"])
def upload_resume():
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    content = ""
    if file.filename.lower().endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
    elif file.filename.lower().endswith(".pdf"):
        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    if text:
                        content += text + "\n"
        except Exception as e:
            return jsonify({"error": f"PDF read error: {e}"}), 500
    else:
        return jsonify({"error": "Unsupported file type. Use PDF or TXT."}), 400

    skills = extract_skills(content)
    recommendations_raw = recommend_jobs(skills)

    recommendations = []
    for job in recommendations_raw:
        recommendations.append({
            "role": job.get("role", "N/A"),
            "avg_salary": float(job.get("avg_salary", 0)),
            "industry_growth": float(job.get("industry_growth", 0)),
            "matched_skills": job.get("matched_skills", [])
        })

    return jsonify(recommendations)

if __name__ == "__main__":
    print("[INFO] Starting Flask backend on http://127.0.0.1:5000")
    app.run(debug=True)
