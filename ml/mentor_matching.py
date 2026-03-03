import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def match_mentors(student_text):
    mentors = pd.read_csv("data/mentors.csv")

    vectorizer = TfidfVectorizer()
    mentor_vectors = vectorizer.fit_transform(mentors["description"])

    student_vector = vectorizer.transform([student_text])

    similarity_scores = cosine_similarity(student_vector, mentor_vectors)

    mentors["score"] = similarity_scores[0]

    return mentors.sort_values(by="score", ascending=False).head(5)
