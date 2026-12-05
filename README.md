# RAG Q&A System – AI-Powered PDF Document Assistant

An AI-powered document question-answering application that allows users to upload a PDF and ask questions about its content. Built using Retrieval-Augmented Generation (RAG), FAISS vector search, Google Gemini, Sentence Transformers, and FastAPI.

## Project Overview

The RAG Q&A System extracts information from uploaded PDF documents and generates context-aware answers using a Large Language Model (LLM).

Instead of generating answers from general knowledge alone, the application retrieves relevant information from the uploaded PDF and uses that context to answer questions.

## Key Features

- Upload and process PDF documents
- Extract text from PDF files
- Split documents into manageable text chunks
- Generate vector embeddings using Sentence Transformers
- Store and search embeddings using FAISS
- Retrieve relevant document content
- Generate answers using Google Gemini
- Display source references, page numbers, and relevance scores
- REST API built with FastAPI
- Docker containerization
- Persistent PDF storage using a host-directory bind mount

## Architecture

```text
PDF Upload
    |
    v
PDF Text Extraction
    |
    v
Text Chunking
    |
    v
Sentence Transformer Embeddings
    |
    v
FAISS Vector Database
    |
    v
User Question
    |
    v
Similarity Search / Retrieval
    |
    v
Relevant Context
    |
    v
Google Gemini LLM
    |
    v
Answer + Sources + Relevance Scores
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API development |
| LangChain | Text processing and chunking |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| Google Gemini | Answer generation |
| PyPDF | PDF text extraction |
| Docker | Application containerization |
| Git & GitHub | Version control |

## Project Structure

```text
RAG-AI-Document-Assistant/
│
├── src/
│   ├── api.py
│   ├── main.py
│   ├── pdf_loader.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── rag.py
│   └── knowledge_base.py
│
├── data/
├── tests/
├── notebooks/
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AkshayaCheerneni/RAG-AI-Document-Assistant.git
cd RAG-AI-Document-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv doc_env
```

Activate it on Windows PowerShell:

```powershell
.\doc_env\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Add your own Gemini API key. Never commit `.env` or expose API keys publicly.

### 5. Run the application

```bash
uvicorn api:app --reload --app-dir src
```

Open the API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/upload-pdf` | Upload a PDF document |
| POST | `/ask` | Ask questions about the uploaded PDF |

## Docker Deployment

Build the Docker image:

```bash
docker build -t rag-qa-app:test .
```

Run the container:

```bash
docker run -d --name rag-qa-container -p 8000:8000 --env-file .env --mount "type=bind,source=C:\RAG_Q&A\data,target=/app/data" rag-qa-app:test
```

Open:

http://localhost:8000/docs

## Example Use Case

1. Upload an AI-related PDF document.
2. Ask: "What is Artificial Intelligence?"
3. The application retrieves relevant text from the PDF.
4. Gemini generates an answer based on the retrieved context.
5. The API returns the answer along with source references.

## Future Improvements

- AWS cloud deployment
- Automated testing
- Frontend interface
- Improved retrieval and evaluation
- Monitoring and logging

## Author

**Akshaya Cheerneni**

GitHub: https://github.com/AkshayaCheerneni