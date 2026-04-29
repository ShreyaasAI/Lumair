"""Dump every non-empty paragraph so we can sanity-check chapter numbering
and preliminary pages."""
from docx import Document
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
doc = Document("LumaAir_Project_Report.docx")
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if t:
        print(f"{i:4d}: {t[:120]}")
