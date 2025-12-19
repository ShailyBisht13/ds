# tourism_rag.py
import json, numpy as np
from sentence_transformers import SentenceTransformer
from llm_engine import run_llm
model = SentenceTransformer("all-MiniLM-L6-v2")
db = json.load(open("models/text_embeddings.json", encoding="utf-8"))
embs = np.array(db["embeddings"])
docs = db["docs"]

def _search(query, topk=3):
    qv = model.encode([query])[0]
    scores = (embs @ qv) / (np.linalg.norm(embs, axis=1)* (np.linalg.norm(qv)+1e-9))
    idx = np.argsort(scores)[::-1][:topk]
    return [(docs[i], float(scores[i])) for i in idx]

TOURISM_PROMPT = open("prompts/tourism_prompt.txt", encoding="utf-8").read()

def answer_tourism_rag(query):
    hits = _search(query, topk=3)
    context = "\n\n".join([f"{h[0]['id']}: {h[0]['text']}" for h in hits])
    system = TOURISM_PROMPT + "\n\nUse the following context:\n" + context
    return run_llm(system, query)
