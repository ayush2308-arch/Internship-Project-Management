from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def recommend_jobs(student_skills, jobs):

    job_texts = []

    for job in jobs:
        job_texts.append(job.skills)

    job_texts.append(student_skills)

    vectorizer = TfidfVectorizer()

    matrix = vectorizer.fit_transform(job_texts)

    similarity = cosine_similarity(matrix[-1], matrix[:-1])

    scores = similarity[0]

    results = []

    for i, job in enumerate(jobs):

        score = scores[i] * 100

        results.append((job, score))

    results.sort(key=lambda x: x[1], reverse=True)

    return results