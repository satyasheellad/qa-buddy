# QA Buddy: design
Purpose: answer questions from our docs and perform small actions.
Users: me first, then my team.
Actions (v1): create_ticket (mock), draft_test_cases, summarize_doc
Data: PDFs converted to Markdown in /knowledge
Rules: ask before any action; never invent answers; name the source file.

## Known limitations
- PDF conversion (MarkItDown) loses most tables and link addresses; the table of contents is messy.
- Scanned PDFs need OCR, which is not set up.
- Before using real company documents, test the converter on the hardest pages and check licenses.