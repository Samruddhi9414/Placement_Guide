from flask import Flask, render_template, request, jsonify, session
import os, json
from utils.resume_parser import extract_text_from_file
from utils.skill_extractor import extract_skills_from_text
from utils.matcher import calculate_match_score
from utils.company_fetcher import fetch_realtime_company_data

app = Flask(__name__)
app.secret_key = "skilltrack-secret-2024"
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload")
def upload():
    return render_template("upload.html")

@app.route("/dashboard")
def dashboard():
    data = session.get("analysis_result")
    if not data:
        return render_template("upload.html", error="Please upload your resume first.")
    return render_template("dashboard.html", data=data)

@app.route("/roadmap")
def roadmap():
    data = session.get("analysis_result")
    if not data:
        return render_template("upload.html", error="Please upload your resume first.")
    return render_template("roadmap.html", data=data)

@app.route("/resources")
def resources():
    data = session.get("analysis_result")
    if not data:
        return render_template("upload.html", error="Please upload your resume first.")
    return render_template("resources.html", data=data)

@app.route("/analyze", methods=["POST"])
def analyze():
    company_name = request.form.get("company", "").strip()
    file = request.files.get("resume")

    if not company_name or not file:
        return jsonify({"error": "Company name and resume are required."}), 400

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    company = fetch_realtime_company_data(company_name)
    if not company or "error" in company:
        return jsonify({"error": f"Could not fetch data for '{company_name}'."}), 404

    resume_text = extract_text_from_file(filepath)
    found, missing = extract_skills_from_text(resume_text, company["required_skills"])
    match_pct, readiness = calculate_match_score(found, company["required_skills"])

    roadmap_data = generate_roadmap(missing)
    resources_data = generate_resources(missing)

    result = {
        "company": company,
        "found_skills": found,
        "missing_skills": missing,
        "match_pct": round(match_pct),
        "readiness": round(readiness),
        "readiness_label": "High" if readiness >= 80 else "Medium" if readiness >= 50 else "Low",
        "roadmap": roadmap_data,
        "resources": resources_data,
    }
    session["analysis_result"] = result
    return jsonify({"redirect": "/dashboard"})


def generate_roadmap(missing_skills):
    roadmap = []
    week = 1
    for skill in missing_skills:
        sl = skill.lower()
        if sl in ["python", "java", "c++"]:
            roadmap.append({"week": f"Week {week}–{week+1}", "title": f"Master {skill}", "desc": f"Complete structured {skill} course + solve 30 LeetCode problems.", "icon": "💻"})
            week += 2
        elif "sql" in sl or "database" in sl:
            roadmap.append({"week": f"Week {week}", "title": f"Database Skills: {skill}", "desc": "Practice complex queries, joins, indexing and optimization.", "icon": "🗄️"})
            week += 1
        elif "aws" in sl or "azure" in sl or "cloud" in sl:
            roadmap.append({"week": f"Week {week}–{week+1}", "title": f"Cloud Certification: {skill}", "desc": f"Complete official {skill} training + hands-on labs.", "icon": "☁️"})
            week += 2
        elif "design" in sl or "architecture" in sl:
            roadmap.append({"week": f"Week {week}", "title": f"System Design: {skill}", "desc": "Study distributed systems, design patterns, and scalability concepts.", "icon": "🏗️"})
            week += 1
        elif "ml" in sl or "machine" in sl or "ai" in sl:
            roadmap.append({"week": f"Week {week}–{week+2}", "title": f"ML/AI: {skill}", "desc": "Build end-to-end ML projects using scikit-learn, TensorFlow or PyTorch.", "icon": "🤖"})
            week += 3
        else:
            roadmap.append({"week": f"Week {week}", "title": f"Learn {skill}", "desc": f"Build a hands-on mini project demonstrating {skill} proficiency.", "icon": "📌"})
            week += 1
    if not roadmap:
        roadmap.append({"week": "Now", "title": "Interview Prep", "desc": "You're technically strong! Focus on mock interviews and behavioural rounds.", "icon": "🎯"})
    return roadmap


def generate_resources(missing_skills):
    resource_map = {
        "python": [{"title": "Python Full Course – freeCodeCamp", "url": "https://www.youtube.com/watch?v=rfscVS0vtbw", "type": "YouTube", "thumb": "https://img.youtube.com/vi/rfscVS0vtbw/mqdefault.jpg"}],
        "java": [{"title": "Java Full Course – Telusko", "url": "https://www.youtube.com/watch?v=BGTx91t8q50", "type": "YouTube", "thumb": "https://img.youtube.com/vi/BGTx91t8q50/mqdefault.jpg"}],
        "c++": [{"title": "C++ Full Course – CodeWithHarry", "url": "https://www.youtube.com/watch?v=j8nAHeVKL08", "type": "YouTube", "thumb": "https://img.youtube.com/vi/j8nAHeVKL08/mqdefault.jpg"}],
        "sql": [{"title": "SQL for Beginners – Programming with Mosh", "url": "https://www.youtube.com/watch?v=7S_tz1z_5bA", "type": "YouTube", "thumb": "https://img.youtube.com/vi/7S_tz1z_5bA/mqdefault.jpg"}],
        "aws": [{"title": "AWS Certified Cloud Practitioner – freeCodeCamp", "url": "https://www.youtube.com/watch?v=3hLmDS179YE", "type": "YouTube", "thumb": "https://img.youtube.com/vi/3hLmDS179YE/mqdefault.jpg"}],
        "machine learning": [{"title": "ML Full Course – Campusx", "url": "https://www.youtube.com/watch?v=GwIo3gDZCVQ", "type": "YouTube", "thumb": "https://img.youtube.com/vi/GwIo3gDZCVQ/mqdefault.jpg"}],
        "system design": [{"title": "System Design Primer – Gaurav Sen", "url": "https://www.youtube.com/watch?v=xpDnVSmNFX0", "type": "YouTube", "thumb": "https://img.youtube.com/vi/xpDnVSmNFX0/mqdefault.jpg"}],
        "data structures": [{"title": "DSA Full Course – Abdul Bari", "url": "https://www.youtube.com/watch?v=0IAPZzGSbME", "type": "YouTube", "thumb": "https://img.youtube.com/vi/0IAPZzGSbME/mqdefault.jpg"}],
    }
    results = []
    for skill in missing_skills:
        sl = skill.lower()
        for key, res in resource_map.items():
            if key in sl or sl in key:
                for r in res:
                    r["skill"] = skill
                    results.append(r)
    if not results:
        results.append({"title": "Top Interview Prep – TechLead", "url": "https://www.youtube.com/watch?v=rEJzOhC5ZtQ", "type": "YouTube", "thumb": "https://img.youtube.com/vi/rEJzOhC5ZtQ/mqdefault.jpg", "skill": "General"})
    return results


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
