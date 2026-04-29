"""Crude text extractor for legacy .doc (Word compound document).

Reads the WordDocument stream, then walks the text characters.
Good enough to reveal headings/sections even if layout is lost.
"""
import olefile, re, sys

path = sys.argv[1] if len(sys.argv) > 1 else "BTech_PROJECT_REPORT_II_FORMAT_25-26.doc"
ole = olefile.OleFileIO(path)
print("Streams:", ole.listdir(), file=sys.stderr)

data = ole.openstream("WordDocument").read()

# Also read 0Table / 1Table for piece descriptor
table = None
for s in ["1Table", "0Table"]:
    try:
        table = ole.openstream(s).read()
        break
    except Exception:
        pass

# Quick & dirty: grab any stretch of printable ASCII >= 3 chars
txt = data.decode("latin-1", errors="ignore")
# Replace nulls with spaces
cleaned = re.sub(r"[\x00-\x08\x0B-\x1F\x7F-\xFF]", " ", txt)
# Collapse runs of spaces
cleaned = re.sub(r" {2,}", " ", cleaned)
# Pull out sequences that look like real text (letters, common punctuation)
tokens = re.findall(r"[A-Za-z0-9][A-Za-z0-9 .,:;()\-/–&'\"]{3,}", cleaned)
# De-dupe consecutive dupes
out = []
prev = None
for t in tokens:
    t = t.strip()
    if t and t != prev:
        out.append(t)
        prev = t
print("\n".join(out))
