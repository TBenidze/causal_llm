import re
import spacy

nlp = spacy.load("en_core_web_sm")


def preprocess(text):
    text = re.sub(r'\r\n', '\n', text)

    text = re.sub(r'\n+', '\n', text)

    text = re.sub(r'[ \t]+', ' ', text)

    text = re.sub(r'\[\d+\]', '', text)

    doc = nlp(text)

    sentences = []

    for sent in doc.sents:
        s = sent.text.strip()

        if len(s.split()) < 5:
            continue

        if not any(token.pos_ == "VERB" for token in sent):
            continue

        sentences.append(s)

    return sentences