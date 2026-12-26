REQUIRED_SECTIONS = [
    "Education",
    "Experience",
    "Projects",
    "Skills",
    "Certifications",
    "Achievements"
]


def calculate_completeness(detected_sections):
    found_sections = []
    missing_sections = []

    for section in REQUIRED_SECTIONS:
        if section in detected_sections:
            found_sections.append(section)
        else:
            missing_sections.append(section)

    total_sections = len(REQUIRED_SECTIONS)

    score = (len(found_sections) / total_sections) * 100

    return round(score, 2), found_sections, missing_sections
