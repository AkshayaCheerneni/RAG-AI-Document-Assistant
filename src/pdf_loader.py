from pypdf import PdfReader


def load_pdf(pdf_path):
    reader = PdfReader(pdf_path)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if not text.strip():
            continue

        documents.append({
            "page": page_number,
            "text": text
        })

    if not documents:
        raise ValueError("No extractable text found in the PDF.")

    return documents


if __name__ == "__main__":
    pdf_path = "data/Knowledge_base.pdf"

    documents = load_pdf(pdf_path)

    print("PDF loaded successfully!")
    print("Number of pages with text:", len(documents))
    print("\nFirst page preview:")
    print(documents[0]["text"][:500])
