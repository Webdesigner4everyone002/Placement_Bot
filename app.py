from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from retriever import load_index, retrieve
from ollama_client import call_ollama

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or specify ["http://127.0.0.1:5500"] if using VSCode Live Server
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    question: str

index, metadata, model = load_index()
@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/query")
def query_api(q: Query):
    contexts = retrieve(q.question, index, metadata, model, top_k=3)
    filtered_contexts = [c for c in contexts if c.get("text") and c["text"].strip()]

    ctx_text = "\n\n".join([c["text"] for c in filtered_contexts])
    if not ctx_text:
        prompt = f"""
You are a helpful AI assistant. Answer the question concisely:
QUESTION: {q.question}
"""
    else:
        prompt = f"""
You are a helpful AI assistant. Use the following CONTEXT to answer the QUESTION.

CONTEXT:
{ctx_text}

QUESTION:
{q.question}

Answer concisely and clearly, focusing only on the relevant context.
- Avoid unrelated information.
- If context is missing, answer based on general knowledge.
"""

    answer = call_ollama(prompt, model="gemma2:2b")
    return {"answer": answer, "sources": [c["source"] for c in contexts]}
