# RAG Assistant

A simple Retrieval-Augmented Generation (RAG) assistant using FastAPI, FAISS, and a frontend for question answering over your documents.

## Features
- Upload and index documents (PDF, DOC, JPG, etc.)
- Retrieve relevant context from indexed documents
- Generate answers using an LLM (Ollama)
- Simple web frontend for interaction

## Project Structure
```
├── app.py                # FastAPI backend
├── build_docs.py         # Script to build the document index
├── chunker.py            # Document chunking logic
├── extractors.py         # File extractors for different formats
├── indexer.py            # Indexing logic (FAISS)
├── ollama_client.py      # Client for Ollama LLM
├── retriever.py          # Retrieval logic
├── data/                 # Indexed data and raw files
│   ├── docs.jsonl
│   ├── faiss.index
│   ├── metadata.json
│   └── raw/              # Raw uploaded documents
├── frontend/
│   ├── index.html        # Web UI
│   └── script.js         # Frontend logic
└── venv/                 # Python virtual environment (not included)
```

## Requirements
- Python 3.10+
- pip
- Ollama (for LLM inference)

## Setup Instructions

### 1. Clone the repository
```
git clone <repo-url>
cd rag-assistant
```

### 2. Create and activate a virtual environment
```
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate
```

### 3. Install dependencies
```
pip install -r requirements.txt
```
*If `requirements.txt` is missing, install manually:*
```
pip install fastapi uvicorn pydantic faiss-cpu
```

### 4. Start Ollama (if not already running)
- Download and install Ollama from https://ollama.com/
- Start Ollama server:
```
ollama serve
```
- Pull a model (e.g., gemma2:2b):
```
ollama pull gemma2:2b
ollama run <model_name>
```


### 5. Build the document index
Place your documents in `data/raw/` and run both commands below (in order):
```
python build_docs.py  
python indexer.py
```

### 6. Start the FastAPI backend
```
uvicorn app:app --reload
```

### 7. Open the Frontend
- Open `frontend/index.html` in your browser (double-click or use Live Server in VS Code).

## Usage
- Ask questions in the web UI. The backend retrieves relevant context and generates an answer using the LLM.

## API Endpoints
- `GET /health` — Health check
- `POST /query` — Query endpoint (expects `{ "question": "..." }`)

## Notes
- Supported document formats: PDF, DOC, JPG, etc.
- All data is stored locally in the `data/` folder.
- You can customize the LLM model in `app.py`.

## Troubleshooting
- If you get CORS errors, make sure the backend allows your frontend origin.
- If Ollama is not running, start it before querying.
- Rebuild the index if you add new documents.

## License
MIT
