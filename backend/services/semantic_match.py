from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')


def semantic_match(student_skills, job_skills):

    emb1 = model.encode([student_skills])

    emb2 = model.encode([job_skills])

    score = cosine_similarity(emb1, emb2)[0][0]

    return score * 100