import spacy
import nltk
from nltk.corpus import wordnet
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download required resources
nltk.download('wordnet')
nltk.download('omw-1.4')

# Load NLP model
nlp = spacy.load("en_core_web_sm")


# ----------------------------
# TEXT PREPROCESSING
# ----------------------------

def preprocess_text(text):

    doc = nlp(text.lower())

    tokens = []

    for token in doc:

        if token.is_stop:
            continue

        if not token.is_alpha:
            continue

        lemma = token.lemma_

        tokens.append(lemma)

    return tokens


# ----------------------------
# SYNONYM EXPANSION
# ----------------------------

def get_synonyms(word):

    synonyms = set()

    for syn in wordnet.synsets(word):

        for lemma in syn.lemmas():

            synonym = lemma.name().replace("_", " ")

            synonyms.add(synonym)

    return list(synonyms)


def expand_with_synonyms(tokens):

    expanded = []

    for word in tokens:

        expanded.append(word)

        syns = get_synonyms(word)

        for s in syns[:3]:
            expanded.append(s)

    return expanded


# ----------------------------
# SKILL NORMALIZATION
# ----------------------------

def normalize_skills(text):

    tokens = preprocess_text(text)

    expanded = expand_with_synonyms(tokens)

    return " ".join(expanded)


# ----------------------------
# TFIDF VECTORIZATION
# ----------------------------

def vectorize_text(text1, text2):

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform([text1, text2])

    return vectors


# ----------------------------
# COSINE SIMILARITY
# ----------------------------

def compute_similarity(vectors):

    score = cosine_similarity(vectors)

    return score[0][1]


# ----------------------------
# MATCH SCORE FUNCTION
# ----------------------------

def match_score(student_skills, job_skills):

    student_processed = normalize_skills(student_skills)

    job_processed = normalize_skills(job_skills)

    vectors = vectorize_text(student_processed, job_processed)

    similarity = compute_similarity(vectors)

    percentage = similarity * 100

    return round(percentage, 2)


# ----------------------------
# EXTRA ANALYSIS FUNCTION
# ----------------------------

def detailed_skill_analysis(student_skills, job_skills):

    student_tokens = preprocess_text(student_skills)

    job_tokens = preprocess_text(job_skills)

    matched = set(student_tokens).intersection(set(job_tokens))

    missing = set(job_tokens) - set(student_tokens)

    result = {

        "matched_skills": list(matched),

        "missing_skills": list(missing),

        "total_student_skills": len(student_tokens),

        "total_job_skills": len(job_tokens)

    }

    return result


# ----------------------------
# DEBUG TEST
# ----------------------------

if __name__ == "__main__":

    student = "python machine learning maths data science"

    job = "python ml math artificial intelligence"

    score = match_score(student, job)

    analysis = detailed_skill_analysis(student, job)

    print("Match Score:", score)

    print("Analysis:", analysis)