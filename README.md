# RAG AI Document Assistant

An AI-powered Retrieval-Augmented Generation (RAG) application that allows users to upload a PDF document and ask questions about its content. The application retrieves relevant information from the uploaded document and generates context-aware answers using Google's Gemini LLM.

## Project Overview

The RAG AI Document Assistant combines document processing, semantic search, vector databases and Large Language Models to provide question answering based on user-uploaded PDF documents.

Instead of relying entirely on the LLM's general knowledge, the system retrieves relevant document chunks and uses them as context to generate answers.

**Key objective:** Build an end-to-end RAG application with PDF processing, vector search, LLM integration, REST API development and Docker containerization.

## Architecture

```mermaid
flowchart TD
    A[PDF Upload] --> B[PDF Text Extraction]
    B --> C[Text Chunking]
    C --> D[Sentence Transformers]
    D --> E[FAISS Vector Database]
    F[User Question] --> G[Question Embedding]
    G --> H[Similarity Search]
    E --> H
    H --> I[Relevant Document Chunks]
    I --> J[Gemini LLM]
    J --> K[Generated Answer + Sources]
    K --> L[FastAPI Response]
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| PDF Processing | PyPDF |
| Text Chunking | LangChain |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| Large Language Model | Google Gemini |
| API Framework | FastAPI |
| API Testing | Swagger UI |
| Containerization | Docker |
| Version Control | Git and GitHub |

## Key Features

- **PDF Upload:** Upload one PDF document at a time.
- **PDF Text Extraction:** Extract text from uploaded PDF files.
- **Text Chunking:** Split extracted text into smaller chunks for efficient retrieval.
- **Semantic Embeddings:** Convert document chunks into numerical vector representations using Sentence Transformers.
- **Vector Search:** Store and retrieve relevant chunks using FAISS similarity search.
- **AI-Powered Answers:** Generate context-aware responses using Google Gemini.
- **Source Attribution:** Return relevant source information, including PDF page numbers and chunk details.
- **Relevance Scoring:** Provide a heuristic relevance score based on FAISS distance.
- **Input Validation:** Handle invalid file types, empty questions and PDFs without extractable text.
- **Docker Support:** Run the application inside a Docker container.

## RAG Workflow

1. The user uploads a PDF document.
2. PyPDF extracts the document text.
3. LangChain splits the text into manageable chunks.
4. Sentence Transformers generates embeddings for the chunks.
5. FAISS stores the embeddings for similarity search.
6. The user's question is converted into an embedding.
7. FAISS retrieves the most relevant document chunks.
8. Retrieved context is passed to Google Gemini.
9. Gemini generates an answer based on the retrieved context.
10. FastAPI returns the answer along with source information and relevance scores.

## Project Structure

```text
RAG-AI-Document-Assistant/
│
├── src/
│   ├── __init__.py
│   ├── api.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── knowledge_base.py
│   ├── main.py
│   ├── pdf_loader.py
│   ├── rag.py
│   ├── retriever.py
│   └── vector_store.py
│
├── data/
│   └── uploaded_document.pdf
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

*Note: The uploaded PDF is local application data and is excluded from the GitHub repository.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AkshayaCheerneni/RAG-AI-Document-Assistant.git
```

### 2. Navigate to the project directory

```bash
cd RAG-AI-Document-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv doc_env
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\doc_env\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Keep your API key private. Never upload your `.env` file to GitHub.

### 7. Run the application

```bash
uvicorn api:app --reload --app-dir src
```

The API will be available at:

```text
http://localhost:8000
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/upload-pdf` | Upload and process a PDF |
| POST | `/ask` | Ask questions about the uploaded PDF |

### API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open:

```text
http://localhost:8000/docs
```

Use Swagger UI to upload a PDF and submit questions.

## Docker Deployment

The application was containerized and tested locally using Docker.

### 1. Build the Docker image

```bash
docker build -t rag-qa-app:test .
```

### 2. Run the Docker container

```bash
docker run -d --name rag-qa-container -p 8000:8000 --env-file .env --mount "type=bind,source=C:\RAG_Q&A\data,target=/app/data" rag-qa-app:test
```

### 3. Verify the running container

```bash
docker ps
```

### 4. Access the application

```text
http://localhost:8000/docs
```

The application uses a bind mount to preserve uploaded PDF data in the local project directory.

## Testing and Validation

The application was tested using FastAPI Swagger UI and Docker.

The following scenarios were validated:

- Successful PDF upload and processing.
- PDF text extraction and chunk generation.
- Embedding generation and FAISS vector storage.
- Question answering using Gemini.
- Retrieval of relevant document chunks.
- Returning answers with source information.
- Rejection of unsupported file types.
- Validation of empty questions.
- Handling PDFs with no extractable text.
- Handling questions before a PDF is uploaded.
- Running the API inside a Docker container.

## Challenges and Learnings

Through this project, I gained practical experience in:

- Understanding Retrieval-Augmented Generation architecture.
- Building a document ingestion and processing pipeline.
- Working with text embeddings and vector databases.
- Implementing semantic similarity search using FAISS.
- Integrating Google Gemini with a RAG pipeline.
- Building REST APIs using FastAPI.
- Containerizing Python applications with Docker.
- Managing environment variables and API credentials.
- Testing APIs and handling application errors.
- Managing source code using Git and GitHub.

## Deployment Status

- Local application successfully developed and tested.
- FastAPI endpoints tested using Swagger UI.
- Docker image built successfully.
- Docker container successfully executed locally.
- Source code and project documentation published on GitHub.
- Cloud deployment is not included in this version.

## Future Enhancements

- Cloud deployment.
- Persistent vector database storage.
- Support for multiple PDF documents.
- Improved retrieval and reranking strategies.
- User authentication.
- Frontend interface for document interaction.

## Author

**Akshaya Cheerneni**

GitHub: [AkshayaCheerneni](https://github.com/AkshayaCheerneni)

Project Repository: [RAG AI Document Assistant](https://github.com/AkshayaCheerneni/RAG-AI-Document-Assistant)