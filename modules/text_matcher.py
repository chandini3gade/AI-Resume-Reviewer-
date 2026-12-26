from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_text_similarity(resume_text, job_description):

    if not resume_text.strip() or not job_description.strip():
        return 0

    documents = [resume_text, job_description]

    try:
        vectorizer = TfidfVectorizer()

        tfidf_matrix = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )

        percentage = similarity[0][0] * 100

        return round(percentage, 2)

    except ValueError:
        return 0
