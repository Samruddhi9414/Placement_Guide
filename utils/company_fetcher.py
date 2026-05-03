import json, os

COMPANY_DB = {
    "amazon": {
        "name": "Amazon",
        "info": "Amazon is a global e-commerce and cloud computing giant, known for AWS, logistics, and innovation at scale. It's one of the top tech employers worldwide.",
        "package": "₹18–45 LPA (India SDE roles)",
        "hiring_process": ["1. Online Assessment (DSA + Reasoning)", "2. Technical Phone Screen", "3. Virtual Onsite (4–5 rounds: DSA, System Design, Leadership Principles)", "4. HR & Offer"],
        "required_skills": ["Data Structures", "Algorithms", "Python", "Java", "System Design", "SQL", "OOP", "AWS", "Problem Solving"]
    },
    "google": {
        "name": "Google",
        "info": "Google LLC is a multinational technology company focused on search, advertising, cloud computing, and AI. Known for its rigorous hiring and engineering culture.",
        "package": "₹20–60 LPA (India SWE roles)",
        "hiring_process": ["1. Resume Screening", "2. Phone Interview (Coding)", "3. Onsite Interviews (4–5 rounds: Algorithms, System Design, Behavioral)", "4. Hiring Committee Review", "5. Offer"],
        "required_skills": ["Algorithms", "Data Structures", "Python", "C++", "System Design", "Distributed Systems", "Machine Learning", "Problem Solving"]
    },
    "microsoft": {
        "name": "Microsoft",
        "info": "Microsoft is a leading technology corporation known for Windows, Azure, Office 365, and enterprise software solutions.",
        "package": "₹20–50 LPA (India SDE roles)",
        "hiring_process": ["1. Online Coding Round", "2. Technical Interviews (3–4 rounds: DSA, Design)", "3. Behavioral / Culture Fit", "4. HR Interview & Offer"],
        "required_skills": ["C#", "Python", "Java", "Azure", "System Design", "Data Structures", "Algorithms", "SQL", ".NET"]
    },
    "infosys": {
        "name": "Infosys",
        "info": "Infosys is a leading Indian IT services company offering consulting, technology, and outsourcing solutions globally.",
        "package": "₹3.6–8 LPA (Fresher roles)",
        "hiring_process": ["1. Online Test (Aptitude + Coding)", "2. Technical Interview", "3. HR Interview"],
        "required_skills": ["Java", "Python", "SQL", "Communication", "Problem Solving", "DBMS", "OOP"]
    },
    "tcs": {
        "name": "TCS",
        "info": "Tata Consultancy Services is India's largest IT company, providing IT services, consulting, and business solutions worldwide.",
        "package": "₹3.36–7 LPA (Fresher roles)",
        "hiring_process": ["1. TCS NQT (National Qualifier Test)", "2. Technical Interview", "3. Managerial Interview", "4. HR Interview"],
        "required_skills": ["Java", "C", "Python", "SQL", "DBMS", "Networking", "Communication", "Aptitude"]
    },
    "atlas copco": {
        "name": "Atlas Copco",
        "info": "Atlas Copco is a Swedish industrial group specializing in compressors, vacuum solutions, industrial tools, and assembly systems.",
        "package": "₹4–10 LPA",
        "hiring_process": ["1. Written Technical Test", "2. Technical Interview (Core + Software)", "3. HR Round"],
        "required_skills": ["C++", "Python", "Embedded Systems", "PLC Programming", "Mechanical Knowledge", "SQL", "Problem Solving"]
    },
}

def fetch_realtime_company_data(company_name):
    key = company_name.lower().strip()
    for db_key, data in COMPANY_DB.items():
        if db_key in key or key in db_key:
            return data
    return {"error": f"No data found for '{company_name}'. Try: Amazon, Google, Microsoft, Infosys, TCS, Atlas Copco."}
