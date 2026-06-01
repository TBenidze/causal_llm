import re

def normalize_text(text):
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text


def clean_triplet(t):
    if not t:
        return None

    cause = t.get("cause")
    relation = t.get("relation")
    effect = t.get("effect")
    confidence = t.get("confidence", 0.0)

    if not cause or not effect or not relation:
        return None

    return {
        "cause": str(cause).strip(),
        "relation": str(relation).strip(),
        "effect": str(effect).strip(),
        "confidence": float(confidence)
    }