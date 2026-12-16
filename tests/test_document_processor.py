
import pytest
from docx import Document
from reportlab.pdfgen import canvas
from backend.document_processor import process_document


# Test 1: TXT document processing
def test_txt_processing(tmp_path):
    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "Employees receive 18 paid leaves per year.",
        encoding="utf-8"
    )

    chunks = process_document(file_path)

    assert len(chunks) > 0
    assert "18 paid leaves" in chunks[0].page_content


# Test 2: PDF document processing
def test_pdf_processing(tmp_path):
    file_path = tmp_path / "sample.pdf"

    pdf = canvas.Canvas(str(file_path))
    pdf.drawString(
        100, 750,
        "Employees receive health insurance."
    )
    pdf.save()

    chunks = process_document(file_path)

    assert len(chunks) > 0
    assert "health insurance" in chunks[0].page_content


# Test 3: Word document processing
def test_docx_processing(tmp_path):
    file_path = tmp_path / "sample.docx"

    document = Document()
    document.add_paragraph(
        "Employees receive 12 sick leaves per year."
    )
    document.save(str(file_path))

    chunks = process_document(file_path)

    assert len(chunks) > 0
    assert "12 sick leaves" in chunks[0].page_content


# Test 4: Document chunking
def test_document_chunking(tmp_path):
    file_path = tmp_path / "large.txt"

    file_path.write_text(
        "This is a sample enterprise policy. " * 500,
        encoding="utf-8"
    )

    chunks = process_document(file_path)

    assert len(chunks) > 1


# Test 5: Source metadata
def test_source_metadata(tmp_path):
    file_path = tmp_path / "policy.txt"

    file_path.write_text(
        "Company travel policy.",
        encoding="utf-8"
    )

    chunks = process_document(file_path)

    assert chunks[0].metadata["source"] == "policy.txt"
