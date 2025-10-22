import streamlit as st
import requests

st.set_page_config(page_title="AI Career Pathfinder 🚀", layout="wide")

# ---- HEADER ----
st.markdown("""
<div style="text-align: center; padding: 10px;">
    <h1 style="color: #4B9CD3;">AI Career Pathfinder 🚀</h1>
    <p style="font-size: 18px; color: #333;">Upload your resume and get top career recommendations based on your skills.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

uploaded_file = st.file_uploader(
    "📄 Upload your Resume (.pdf or .txt)",
    type=["pdf", "txt"]
)

if uploaded_file:
    with st.spinner("Analyzing your resume..."):
        files = {"file": uploaded_file}
        try:
            response = requests.post("http://127.0.0.1:5000/upload_resume", files=files, timeout=30)
            if response.status_code == 200:
                recommendations = response.json()

                if not recommendations:
                    st.warning("No suitable jobs found based on your skills.")
                else:
                    st.success("✅ Resume processed successfully!")
                    st.subheader("Top Career Recommendations:")

                    # Two-column layout
                    cols = st.columns(2)
                    for i, job in enumerate(recommendations):
                        avg_salary = job.get("avg_salary", 0)
                        industry_growth = job.get("industry_growth", 0) * 100
                        matched_skills = job.get("matched_skills", [])

                        # Highlight top 3 jobs with gradient background
                        bg_color = "#e6f7ff" if i < 3 else "#f0f8ff"
                        box_shadow = "5px 5px 15px #ccc" if i < 3 else "2px 2px 10px #ccc"
                        col = cols[i % 2]

                        skills_badges = " ".join([f'<span style="background-color:#4B9CD3; color:white; padding:3px 8px; border-radius:5px; margin:2px;">{s}</span>' for s in matched_skills])

                        col.markdown(f"""
                            <div style="border: 2px solid #4B9CD3; border-radius: 15px; padding: 20px; margin-bottom: 20px; background: {bg_color}; box-shadow: {box_shadow};">
                                <h2 style="color:#0B3D91;">{job.get('role','N/A')}</h2>
                                <p><b>Average Salary:</b> <span style="color:#27ae60;">{avg_salary} LPA</span></p>
                                <p><b>Industry Growth:</b> <span style="color:#e67e22;">{industry_growth:.1f}%</span></p>
                                <p><b>Matched Skills:</b> {skills_badges}</p>
                            </div>
                        """, unsafe_allow_html=True)

            else:
                st.error(f"❌ Error fetching recommendations: {response.status_code}")
        except requests.exceptions.RequestException:
            st.error("❌ Could not connect to backend. Make sure Flask app is running on http://127.0.0.1:5000")
