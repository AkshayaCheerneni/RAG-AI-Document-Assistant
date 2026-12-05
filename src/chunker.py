
from pathlib import Path

from pdf_loader import load_pdf
from langchain_text_splitters import RecursiveCharacterTextSplitter


# Locate the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Original PDF used for initial testing
DEFAULT_PDF_PATH = PROJECT_ROOT / "data" / "Knowledge_base.pdf"


# Create the text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)


# Convert PDF pages into chunks
def create_chunks(pdf_path):

    documents = load_pdf(str(pdf_path))

    chunks = []

    for document in documents:

        page_number = document["page"]
        page_text = document["text"]

        page_chunks = text_splitter.split_text(page_text)

        for chunk in page_chunks:

            chunks.append({
                "text": chunk,
                "page": page_number,
                "source": Path(pdf_path).name
            })

    if not chunks:
        raise ValueError("No text chunks could be created from the PDF.")

    return chunks


# Keep the original project workflow working
chunks = create_chunks(DEFAULT_PDF_PATH)


if __name__ == "__main__":

    print("PDF loaded successfully!")
    print("Number of chunks:", len(chunks))

    print("\nFirst chunk:")
    print(chunks[0]["text"])

    print("\nFirst chunk page:")
    print(chunks[0]["page"])

