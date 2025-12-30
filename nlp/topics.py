from sklearn.feature_extraction.text import TfidfVectorizer

ROMANIAN_STOPWORDS = [
    "si", "sau", "dupa", "la", "cu", "din", "pe", "pentru",
    "este", "sunt", "o", "un", "in", "de", "a", "mai",
    "meu", "mea", "zilnic", "azi"
]

def extract_topics(texts, top_k=5):
    vectorizer = TfidfVectorizer(stop_words=ROMANIAN_STOPWORDS)
    X = vectorizer.fit_transform(texts)

    scores = X.sum(axis=0).A1
    terms = vectorizer.get_feature_names_out()

    ranked = sorted(zip(terms, scores), key=lambda x: x[1], reverse=True)
    return [term for term, _ in ranked[:top_k]]
