import json
import random
import os

BASE = os.path.dirname(os.path.dirname(__file__))

def load_intents(path=None):
    p = path or os.path.join(BASE, "intents.json")
    # allow using root intents if present
    if not os.path.exists(p):
        p = os.path.join(os.path.dirname(BASE), "intents.json")
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)

def normalize(s):
    return s.strip().lower()

def tokenize(s):
    import re
    return re.sub(r'[^\w\s]', ' ', s).split()

def score_intent(intent, text):
    t = normalize(text)
    # substring high-match
    for p in intent.get("patterns", []):
        if p and normalize(p) in t:
            return 100
    # token overlap
    tokens = set(tokenize(t))
    score = 0
    for p in intent.get("patterns", []):
        for w in tokenize(p):
            if w in tokens:
                score += 1
    return score

def get_response(text, intents=None):
    if intents is None:
        intents = load_intents()
    candidates = []
    for it in intents.get("intents", []):
        candidates.append( (it, score_intent(it, text)) )
    candidates.sort(key=lambda x: x[1], reverse=True)
    if not candidates or candidates[0][1] <= 0:
        # fallback
        for it in intents.get("intents", []):
            if it.get("tag") == "fallback":
                return random.choice(it.get("responses", ["Sorry, I didn't get that."]))
        return "Sorry, I didn't get that."
    best = candidates[0][0]
    return random.choice(best.get("responses", ["Okay."]))
