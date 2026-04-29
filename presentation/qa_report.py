"""QA audit for the generated report: list headings, count figures/tables,
check chapter numbering and preliminary pages."""
from docx import Document
from docx.oxml.ns import qn

doc = Document("LumaAir_Project_Report.docx")

headings = []
figures = 0
tables_inline_refs = 0
para_total = len(doc.paragraphs)

for p in doc.paragraphs:
    style = p.style.name if p.style else ""
    if style.startswith("Heading") or style in ("Title",):
        headings.append((style, p.text))
    # count inline images
    for run in p.runs:
        drawings = run._element.findall(".//" + qn("w:drawing"))
        figures += len(drawings)
    if p.text.strip().lower().startswith("table "):
        tables_inline_refs += 1

print(f"Total paragraphs : {para_total}")
print(f"Inline images    : {figures}")
print(f"Native tables    : {len(doc.tables)}")
print(f"Headings         : {len(headings)}")
print()
print("--- HEADING OUTLINE ---")
for style, text in headings:
    indent = "  " * (int(style[-1]) - 1 if style[-1].isdigit() else 0)
    print(f"{indent}[{style}] {text}")
