import json
import spacy

nlp = spacy.load("en_core_web_md")


def load_gold(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize(text):

    if not text:
        return ""

    doc = nlp(str(text).lower())

    tokens = []

    for token in doc:

        if token.is_stop:
            continue

        if token.is_punct:
            continue

        tokens.append(token.lemma_)

    return " ".join(tokens)


def span_match(a, b):

    if not a or not b:
        return False

    a = normalize(a)
    b = normalize(b)

    # exact
    if a == b:
        return True

    # containment
    if a in b or b in a:
        return True

    # semantic fallback
    sim = nlp(a).similarity(nlp(b))

    return sim >= 0.60


def relation_match(pred_relation, gold_relation):

    if not pred_relation or not gold_relation:
        return False

    return span_match(
        pred_relation,
        gold_relation
    )


def match_pair(pred, gold):

    cause_ok = span_match(
        pred.get("cause"),
        gold.get("cause")
    )

    effect_ok = span_match(
        pred.get("effect"),
        gold.get("effect")
    )

    relation_ok = relation_match(
        pred.get("relation"),
        gold.get("relation")
    )

    return (
        cause_ok
        and effect_ok
        and relation_ok
    )


def evaluate(predictions, gold):

    predictions = [
        p for p in predictions
        if p
        and p.get("cause")
        and p.get("effect")
    ]

    tp = 0
    matched_gold = set()

    for p in predictions:

        for i, g in enumerate(gold):

            if i in matched_gold:
                continue

            if match_pair(p, g):

                tp += 1
                matched_gold.add(i)
                break

    fp = len(predictions) - tp
    fn = len(gold) - tp

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall
        else 0
    )

    return precision, recall, f1