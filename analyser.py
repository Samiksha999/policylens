import spacy

nlp = spacy.load("en_core_web_sm")

OBLIGATION_KEYWORDS = ["must", "shall", "required", "obliged", "mandatory"]
RISK_KEYWORDS = ["penalty", "violation", "prohibited", "non-compliance", "risk", "harm"]

def extract_obligations(text):
    sentences = text.split(".")
    obligations = []
    for sentence in sentences:
        if any(word in sentence.lower() for word in OBLIGATION_KEYWORDS):
            obligations.append(sentence.strip())
    return obligations

def extract_risks(text):
    sentences = text.split(".")
    risks = []
    for sentence in sentences:
        if any(word in sentence.lower() for word in RISK_KEYWORDS):
            risks.append(sentence.strip())
    return risks

def extract_entities(text):
    doc = nlp(text[:10000])
    entities = {}
    for ent in doc.ents:
        if ent.label_ not in entities:
            entities[ent.label_] = []
        if ent.text not in entities[ent.label_]:
            entities[ent.label_].append(ent.text)
    return entities