import re

def extract_skills_from_text(text, required_skills):
    text_lower = text.lower()
    found = []
    missing = []
    for skill in required_skills:
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text_lower):
            found.append(skill)
        else:
            missing.append(skill)
    return found, missing
