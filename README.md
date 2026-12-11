# AI Document Summarizer

A local document summarization app powered by **Ollama (`qwen2.5:7b`)**, **PyMuPDF**, **Tesseract OCR**, and **Streamlit**. Supports PDF (including scanned PDFs), Word (`.docx`), and image (`.jpg`, `.jpeg`, `.png`) files.

## Prerequisites

1. **Python 3.10+**
2. **Ollama** — [Install Ollama](https://ollama.com/) and pull the model:
   ```bash
   ollama pull qwen2.5:7b
   ```
3. **Tesseract OCR** (required for scanned PDFs and images):
   - **Windows:** Install from [UB Mannheim Tesseract](https://github.com/UB-Mannheim/tesseract/wiki) (default path: `C:\Program Files\Tesseract-OCR\tesseract.exe`).
   - **Linux/macOS:** `sudo apt install tesseract-ocr` or `brew install tesseract`.

## Setup

1. **Create and activate a virtual environment:**
   ```powershell
   python -m venv myvenv
   .\myvenv\Scripts\Activate.ps1
   ```

2. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**
   Copy `.env.example` to `.env` and adjust values if needed:
   ```powershell
   copy .env.example .env
   ```

## Run the App

```powershell
streamlit run app.py
```
