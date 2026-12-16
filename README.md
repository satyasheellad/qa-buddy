# qa-buddy
Hands on learning, build a qa-buddy

# QA Buddy
A chatbot that answers questions from our documents and performs small actions, with approval.

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest
```

## When to use .venv
- Activate it for anything that starts with python or pip.
- Git commands and file editing do not need it.
- No (.venv) at the start of the prompt means it is off. Activate it before running Python.

## Talk to QA Buddy
1. Copy .env.example to .env and paste your own API key into it. Never commit .env.
2. Activate the environment: .\.venv\Scripts\Activate.ps1
3. Run: python -m src.chat
Type reset to start over, quit to exit.

## Keep documents in sync
Run: python -m src.pdf_sync
It converts new or changed PDFs, skips unchanged ones, and deletes Markdown for removed PDFs.