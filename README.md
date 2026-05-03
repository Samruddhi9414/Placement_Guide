# ⚡ SkillTrack — AI-Powered Career Intelligence

A multi-page Flask web application that analyzes your resume against real company requirements and generates a personalized career preparation plan.

## 🚀 Features
- **Resume Parsing** — PDF & DOCX support via pdfplumber / python-docx
- **NLP Skill Extraction** — Regex-based matching (upgradeable to spaCy)
- **Company Matching** — Amazon, Google, Microsoft, Infosys, TCS, Atlas Copco
- **Dashboard** — Skill match %, readiness score, gap analysis
- **Roadmap** — Week-by-week preparation timeline
- **Resources** — Curated YouTube links per missing skill
- **Modern Dark UI** — Syne + DM Sans fonts, animated hero, responsive

## 📁 Project Structure
```
skilltrack/
├── app.py                  # Flask routes + logic
├── requirements.txt
├── utils/
│   ├── resume_parser.py    # PDF/DOCX text extraction
│   ├── skill_extractor.py  # NLP skill matching
│   ├── matcher.py          # Score calculation
│   └── company_fetcher.py  # Company database
├── templates/
│   ├── base.html           # Layout + navbar
│   ├── index.html          # Landing page
│   ├── upload.html         # Resume upload form
│   ├── dashboard.html      # Results dashboard
│   ├── roadmap.html        # Preparation roadmap
│   └── resources.html      # Learning resources
└── static/
    └── css/main.css        # Full design system
```

## ⚙️ Setup & Run

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```

Open **http://localhost:5000** in your browser.

## 🛠️ Tech Stack
- **Backend**: Python · Flask
- **Parsing**: pdfplumber · python-docx
- **Frontend**: Jinja2 · HTML5 · CSS3 (custom design system)
- **Fonts**: Syne (display) · DM Sans (body) via Google Fonts
- **Deploy**: Railway, Render, or any Python host

## 📌 How to Add More Companies
Edit `utils/company_fetcher.py` and add an entry to `COMPANY_DB`:
```python
"your company": {
    "name": "Your Company",
    "info": "Description...",
    "package": "₹X–Y LPA",
    "hiring_process": ["1. ...", "2. ..."],
    "required_skills": ["Python", "SQL", ...]
}
```
