from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(job_description, resumes):

    # Convert pandas series to list
    resumes = resumes.tolist()

    # Combine JD + resumes
    documents = [job_description] + resumes

    # TF-IDF Vectorization
    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(documents)

    # Cosine Similarity
    similarity_scores = cosine_similarity(
        vectors[0:1],
        vectors[1:]
    ).flatten()

    return similarity_scores