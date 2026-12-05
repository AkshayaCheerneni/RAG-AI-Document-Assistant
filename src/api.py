
from pathlib import Path

from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel

from rag import ask_rag
from knowledge_base import knowledge_base
from embeddings import model


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
SAVED_PDF = DATA_DIR / "uploaded_document.pdf"
STAGING_DIR = DATA_DIR / "upload_staging"


# Create FastAPI application
app = FastAPI(
    title="RAG Q&A API",
    description="Ask questions about your uploaded PDF documents.",
    version="1.0.0"
)


# Request model
class QuestionRequest(BaseModel):
    question: str


# Automatically load the previous PDF when the server starts
@app.on_event("startup")
def load_existing_document():

    if SAVED_PDF.exists():

        try:
            result = knowledge_base.load_document(SAVED_PDF)

            print("Previous PDF loaded successfully!")
            print(result)

        except Exception as e:
            print(f"Could not load previous PDF: {e}")

    else:
        print("No previously uploaded PDF found.")


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "RAG Q&A API is running successfully!"
    }


# Upload PDF endpoint
@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    # Validate file extension
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    staged_pdf = None

    try:
        # Read uploaded file
        contents = await file.read()

        if not contents:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty."
            )

        # Create directories
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        STAGING_DIR.mkdir(parents=True, exist_ok=True)

        # Save temporarily without replacing the existing PDF
        staged_pdf = STAGING_DIR / "uploaded_document.pdf"
        staged_pdf.write_bytes(contents)

        # Process the new PDF
        result = knowledge_base.load_document(staged_pdf)

        # Replace the saved PDF only after successful processing
        staged_pdf.replace(SAVED_PDF)

        return {
            "message": "PDF uploaded and processed successfully!",
            "filename": SAVED_PDF.name,
            "chunks": result["chunks"],
            "vectors": result["vectors"]
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Failed to process PDF: {str(e)}"
        )

    finally:
        if staged_pdf is not None and staged_pdf.exists():
            staged_pdf.unlink()

        await file.close()


# Ask question endpoint
@app.post("/ask")
def ask_question(request: QuestionRequest):

    # Validate question
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    # Check whether a PDF has been uploaded
    if knowledge_base.index is None:
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF before asking questions."
        )

    try:

        result = ask_rag(
            question=request.question,
            model=model,
            index=knowledge_base.index,
            chunks=knowledge_base.chunks
        )

        return result

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate answer: {str(e)}"
        ) 




