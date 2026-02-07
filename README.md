# 📄 PDF to Markdown Converter

A single-page Streamlit app that lets you upload a PDF, select a page range, and download the result as a Markdown file.

---

## Prerequisites

- **Python 3.10+** installed and on your PATH
- **UV** package manager ([install guide](https://docs.astral.sh/uv/getting-started/installation/))

### Install UV (Windows — PowerShell)

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

After installation, **restart your terminal** so the `uv` command is available.

---

## Quick Start (Windows / VS Code)

1. **Open the project folder** in VS Code.

2. **Open the VS Code integrated terminal** (`Ctrl + `` ` ``).

3. **Create a virtual environment and install dependencies** — one command:

   ```powershell
   uv sync
   ```

   This reads `pyproject.toml`, creates a `.venv` folder, and installs everything.

4. **Run the app:**

   ```powershell
   uv run streamlit run app.py
   ```

5. Your browser will open at **http://localhost:8501**. That's it!

---

## Usage

1. Upload any PDF file.
2. Enter the start and end page numbers.
3. Click **Process**.
4. Click **Download Markdown** to save the `.md` file.

---

## Project Structure

```
pdf_to_md/
├── app.py              # Streamlit application
├── pyproject.toml      # Project metadata & dependencies (UV)
└── README.md           # This file
```

---

## Notes

- Page numbers are **1-indexed** (human-friendly).
- The Markdown conversion is handled by [pymupdf4llm](https://github.com/pymupdf/RAG), which preserves headings, tables, and images as Markdown-compatible text.
- No data leaves your machine — everything runs locally.
