import io
import os
import fitz  # PyMuPDF
import docx
from PIL import Image
import pytesseract

# Ensure Tesseract is found on Windows if not on PATH
_TESSERACT_DEFAULT = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
if os.path.exists(_TESSERACT_DEFAULT):
    pytesseract.pytesseract.tesseract_cmd = _TESSERACT_DEFAULT


def _ocr_page(page: fitz.Page) -> str:
    """Render a PDF page to an image and extract text via Tesseract OCR."""
    pix = page.get_pixmap(dpi=300)
    img = Image.open(io.BytesIO(pix.tobytes("png")))
    return pytesseract.image_to_string(img)


def _extract_from_pdf(file_bytes: bytes, on_ocr_page=None) -> tuple[str, int]:
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    total_pages = len(doc)
    pages = []
    for i, page in enumerate(doc):
        text = page.get_text()
        if not text.strip():
            print(f"[OCR] Scanned page detected — running OCR on page {i + 1}/{total_pages}...")
            if on_ocr_page:
                on_ocr_page(i + 1, total_pages)
            text = _ocr_page(page)
        pages.append(text)
    doc.close()
    return "\n\n".join(pages).strip(), total_pages


def _extract_from_docx(file_bytes: bytes) -> tuple[str, int]:
    import math
    doc = docx.Document(io.BytesIO(file_bytes))
    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
    word_count = sum(len(p.split()) for p in paragraphs)
    page_count = max(1, math.ceil(word_count / 300))
    return "\n\n".join(paragraphs).strip(), page_count


def _extract_from_image(file_bytes: bytes, on_ocr_page=None) -> tuple[str, int]:
    print("[OCR] Image detected — running OCR...")
    if on_ocr_page:
        on_ocr_page(1, 1)
    img = Image.open(io.BytesIO(file_bytes))
    text = pytesseract.image_to_string(img)
    return text.strip(), 1


def extract_text(file_bytes: bytes, filename: str, on_ocr_page=None) -> tuple[str, int]:
    """Extract text and page count from a PDF, DOCX, or image file."""
    lower = filename.lower()
    if lower.endswith(".docx"):
        return _extract_from_docx(file_bytes)
    if lower.endswith((".jpg", ".jpeg", ".png")):
        return _extract_from_image(file_bytes, on_ocr_page=on_ocr_page)
    return _extract_from_pdf(file_bytes, on_ocr_page=on_ocr_page)
