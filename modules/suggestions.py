def generate_suggestions(matched_skills, missing_skills):

    suggestions = []

    if missing_skills:
        suggestions.append(
            "Consider developing these skills: "
            + ", ".join(missing_skills)
        )

    if len(matched_skills) < 3:
        suggestions.append(
            "Add more relevant technical skills to your resume."
        )

    if len(matched_skills) >= 3:
        suggestions.append(
            "Highlight your matching skills in your projects "
            "and work experience."
        )

    if not suggestions:
        suggestions.append(
            "Your resume covers all detected job skills. "
            "Continue improving your project descriptions."
        )

    return suggestions
