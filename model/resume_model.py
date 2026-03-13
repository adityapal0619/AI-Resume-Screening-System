from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from pdfminer.high_level import extract_text


def analyze_resume(path):

    # Extract resume text
    resume_text = extract_text(path)

    # Job description
    job_description = """
    Python developer
    Machine learning
    Data analysis
    Flask
    API development
    SQL
    """

    documents = [resume_text, job_description]

    # Convert text to vectors
    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(documents)

    # Calculate similarity
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])

    score = round(similarity[0][0] * 100, 2)

    return score