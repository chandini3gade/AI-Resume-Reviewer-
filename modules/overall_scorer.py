def calculate_overall_score(
    skill_score,
    text_similarity,
    completeness_score
):

    overall_score = (
        (skill_score * 0.50) +
        (text_similarity * 0.30) +
        (completeness_score * 0.20)
    )

    return round(overall_score, 2)
