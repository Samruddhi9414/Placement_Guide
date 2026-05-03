def calculate_match_score(found_skills, required_skills):
    if not required_skills:
        return 100.0, 100.0
    match_pct = (len(found_skills) / len(required_skills)) * 100
    readiness = match_pct
    return match_pct, readiness
