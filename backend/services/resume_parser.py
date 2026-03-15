import spacy
from pdfminer.high_level import extract_text

nlp = spacy.load("en_core_web_sm")

SKILL_DB = [
    "python","java","c++","machine learning","deep learning",
    "nlp","data science","sql","django","flask",
    "react","node","javascript","html","css",
    "tensorflow","pytorch","pandas","numpy"
]

def extract_resume_text(path):

    text = extract_text(path)

    return text


def extract_skills(text):

    text = text.lower()

    doc = nlp(text)

    found = set()

    for token in doc:
        if token.lemma_ in SKILL_DB:
            found.add(token.lemma_)

    for skill in SKILL_DB:
        if skill in text:
            found.add(skill)

    return list(found)


def parse_resume(path):

    text = extract_resume_text(path)

    skills = extract_skills(text)

    return skills