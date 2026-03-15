from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def similarity(resume,job):

    vect=TfidfVectorizer()

    tfidf=vect.fit_transform([resume,job])

    score=cosine_similarity(tfidf[0],tfidf[1])

    return score[0][0]*100