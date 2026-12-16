from pathlib import Path
from pypdf import PdfReader
from docx import Document as WordDocument
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_pdf(file_path):
    reader = PdfReader(file_path)
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": Path(file_path).name,
                        "page": page_number
                    }
                )
            )

    return documents


def load_docx(file_path):
    doc = WordDocument(file_path)

    text = "\n".join(
        paragraph.text for paragraph in doc.paragraphs
        if paragraph.text.strip()
    )

    return [
        Document(
            page_content=text,
            metadata={"source": Path(file_path).name}
        )
    ] if text.strip() else []


def load_txt(file_path):
    text = Path(file_path).read_text(encoding="utf-8")

    return [
        Document(
            page_content=text,
            metadata={"source": Path(file_path).name}
        )
    ] if text.strip() else []


def load_document(file_path):
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return load_pdf(file_path)

    elif extension == ".docx":
        return load_docx(file_path)

    elif extension == ".txt":
        return load_txt(file_path)

    else:
        raise ValueError("Unsupported file format")


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    return splitter.split_documents(documents)


def process_document(file_path):
    documents = load_document(file_path)
    chunks = split_documents(documents)

    return chunks
