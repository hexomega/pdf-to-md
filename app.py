"""
PDF to Markdown Converter
A simple Streamlit app that splits a PDF by page range and converts it to Markdown.
"""

import io
import tempfile
from pathlib import Path

import pymupdf          # PyMuPDF — PDF splitting
import pymupdf4llm      # PyMuPDF's Markdown converter
import streamlit as st

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="PDF → Markdown", page_icon="📄", layout="centered")

st.title("📄 PDF to Markdown Converter")
st.markdown("Upload a PDF, pick a page range, and get a Markdown file.")

# ── File upload ──────────────────────────────────────────────────────────────
uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file is not None:
    # Open the PDF to get page count
    pdf_bytes = uploaded_file.read()
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    total_pages = len(doc)

    st.info(f"**{uploaded_file.name}** — {total_pages} page(s)")

    # ── Page range inputs ────────────────────────────────────────────────────
    col1, col2 = st.columns(2)
    with col1:
        start_page = st.number_input(
            "From page", min_value=1, max_value=total_pages, value=1, step=1
        )
    with col2:
        end_page = st.number_input(
            "To page", min_value=1, max_value=total_pages, value=total_pages, step=1
        )

    if start_page > end_page:
        st.error("Start page cannot be greater than end page.")
    else:
        st.write(f"Selected range: **page {start_page}** → **page {end_page}**")

        # ── Process button ───────────────────────────────────────────────────
        if st.button("🚀 Process", type="primary"):
            with st.spinner("Splitting PDF and converting to Markdown…"):

                # 1) Split: keep only the selected page range
                split_doc = pymupdf.open()  # new empty PDF
                # PyMuPDF pages are 0-indexed
                split_doc.insert_pdf(doc, from_page=start_page - 1, to_page=end_page - 1)

                # 2) Save the split PDF to a temp file (pymupdf4llm needs a file path)
                tmp = tempfile.NamedTemporaryFile(suffix=".pdf", delete=False)
                tmp_path = tmp.name
                tmp.close()  # Close first so PyMuPDF can write on Windows
                split_doc.save(tmp_path)

                split_doc.close()

                # 3) Convert split PDF → Markdown
                md_text = pymupdf4llm.to_markdown(tmp_path)

                # Clean up temp file
                Path(tmp_path).unlink(missing_ok=True)

            st.success("Done! Your Markdown file is ready.")

            # ── Prepare filename and auto-download ───────────────────────────
            original_stem = Path(uploaded_file.name).stem
            md_filename = f"{original_stem}_p{start_page}-{end_page}.md"

            st.download_button(
                label="⬇️ Download Markdown",
                data=md_text,
                file_name=md_filename,
                mime="text/markdown",
            )

            # ── Preview ──────────────────────────────────────────────────────
            with st.expander("Preview Markdown output", expanded=False):
                st.text_area("Markdown", md_text, height=400)

    doc.close()