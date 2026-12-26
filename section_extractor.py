import re

SECTIONS = {
    "Education": [
        "education",
        "academic background",
        "qualifications"
    ],
    "Experience": [
        "experience",
        "work experience",
        "professional experience",
        "employment history"
    ],
    "Projects": [
        "projects",
        "personal projects",
        "academic projects"
    ],
    "Skills": [
        "skills",
        "technical skills",
        "technical expertise"
    ],
    "Certifications": [
        "certifications",
        "certificates",
        "licenses"
    ],
    "Achievements": [
        "achievements",
        "awards",
        "accomplishments"
    ]
}


def detect_sections(text):
    detected_sections = []

    for section, keywords in SECTIONS.items():
        for keyword in keywords:
            pattern = r'\b' + re.escape(keyword) + r'\b'

            if re.search(pattern, text, re.IGNORECASE):
                detected_sections.append(section)
                break

    return detected_sections 

