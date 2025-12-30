import spacy

nlp = spacy.load("en_core_web_sm")

def extract_entities(texts):
    entities = []
    for text in texts:
        doc = nlp(text)
        for ent in doc.ents:
            entities.append((ent.text, ent.label_))
    return entities