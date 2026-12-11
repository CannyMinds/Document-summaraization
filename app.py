import time
import streamlit as st
from document_processor import extract_text
from summarizer import summarize

st.set_page_config(page_title="Document Summarizer", layout="wide")
st.markdown(
    "<style>[data-stale='true'] { display: none !important; }</style>",
    unsafe_allow_html=True,
)
st.title("AI Document Summarizer")
st.caption("Powered by Ollama · Qwen2.5:7B · Runs locally")

uploaded_file = st.file_uploader("Upload a PDF, Word, or Image document", type=["pdf", "docx", "jpg", "jpeg", "png"])

if uploaded_file:
    file_bytes = uploaded_file.read()
    file_key = f"{uploaded_file.name}:{len(file_bytes)}"

    if st.session_state.get("file_key") != file_key:
        with st.status("Extracting text from document...", expanded=True) as status:
            def _log_ocr(page_num: int, total: int):
                status.update(label=f"Scanned PDF detected — running OCR on page {page_num}/{total}...")
                st.write(f"Running OCR on page {page_num} of {total}...")

            text, page_count = extract_text(file_bytes, uploaded_file.name, on_ocr_page=_log_ocr)
            status.update(label="Text extraction complete!", state="complete", expanded=False)

        st.session_state["file_key"] = file_key
        st.session_state["extracted_text"] = text
        st.session_state["page_count"] = page_count
    else:
        text = st.session_state["extracted_text"]
        page_count = st.session_state["page_count"]

    st.info(f"**File:** {uploaded_file.name} · **Pages:** {page_count}")

    left, right = st.columns(2)

    with left:
        st.subheader("Extracted Text")
        st.text_area("", value=text, height=500, label_visibility="collapsed")

    with right:
        st.subheader("Summary")
        if st.button("Generate Summary", type="primary"):
            if not text.strip():
                st.error("No text could be extracted from this document.")
            else:
                with st.spinner("Summarizing with Qwen2.5:7B…"):
                    start = time.time()
                    summary = summarize(text)
                    elapsed = time.time() - start

                import math
                summary_pages = max(1, math.ceil(len(summary.split()) / 300))
                st.markdown(
                    f'<div style="height:500px;overflow-y:auto;border:1px solid #e0e0e0;'
                    f'border-radius:6px;padding:12px;font-size:14px;line-height:1.6">'
                    f'{summary.replace(chr(10), "<br>")}</div>',
                    unsafe_allow_html=True,
                )
                st.caption(f"Pages: {page_count} → Summary: {summary_pages} page(s) · Processing time: {elapsed:.1f}s")
