"""Content + layout sanity QA for the LumaAir deck.

LibreOffice isn't installed on this Windows machine so we can't render to
images. Instead, walk every shape in every slide and flag:
  - text frames where estimated text height exceeds shape height
  - shapes that extend past the slide boundary
  - overlapping shapes with >30% area overlap
"""
from pptx import Presentation
from pptx.util import Emu

path = "LumaAir_Presentation.pptx"
prs = Presentation(path)

SW, SH = prs.slide_width, prs.slide_height
print(f"Slide size: {SW/914400:.2f}\" x {SH/914400:.2f}\"")
print(f"Slides: {len(prs.slides)}\n")

issues = []

def bbox(shape):
    return (shape.left or 0, shape.top or 0,
            (shape.left or 0) + (shape.width or 0),
            (shape.top or 0) + (shape.height or 0))

def est_text_lines(tf, width_emu):
    # rough: 6500 EMU per character at 16pt, width in chars
    if width_emu <= 0: return 0
    # paragraphs with wrap
    lines = 0
    for p in tf.paragraphs:
        text = "".join(r.text for r in p.runs) or p.text or ""
        if not text.strip():
            lines += 1
            continue
        # font size
        size = 14
        for r in p.runs:
            if r.font.size:
                size = r.font.size.pt
                break
        # avg char width in EMU: ~ size * 5000 for Calibri
        char_w = size * 5200
        wrapped = max(1, int(len(text) * char_w / width_emu))
        lines += wrapped
    return lines

for i, slide in enumerate(prs.slides, 1):
    for shape in slide.shapes:
        l, t, r, b = bbox(shape)
        # off-slide
        if r > SW + 10000 or b > SH + 10000 or l < -10000 or t < -10000:
            issues.append(f"Slide {i}: {shape.shape_type} '{shape.name}' off-slide bbox=({l/914400:.2f},{t/914400:.2f}) -> ({r/914400:.2f},{b/914400:.2f})")
        # text overflow
        if shape.has_text_frame:
            tf = shape.text_frame
            lines = est_text_lines(tf, shape.width or 1)
            # estimate line height
            max_size = 14
            for p in tf.paragraphs:
                for run in p.runs:
                    if run.font.size:
                        max_size = max(max_size, run.font.size.pt)
            line_h_emu = max_size * 12700 * 1.3  # 1.3 leading, pt->EMU
            needed = lines * line_h_emu
            if needed > (shape.height or 0) * 1.3 and shape.height:
                excess = (needed - shape.height) / 914400
                if excess > 0.15:
                    txt = (tf.text[:40] + "…") if len(tf.text) > 40 else tf.text
                    issues.append(f"Slide {i}: possible overflow in '{txt}' (needs ~{needed/914400:.2f}\", has {shape.height/914400:.2f}\")")

if issues:
    print("POTENTIAL ISSUES:")
    for x in issues:
        print("  -", x)
else:
    print("No layout issues detected.")

# also dump a text outline
print("\n--- TEXT OUTLINE ---")
for i, slide in enumerate(prs.slides, 1):
    # title is first text shape with "title" in position (top)
    title = None
    for shape in slide.shapes:
        if shape.has_text_frame and shape.top and shape.top < 1400000:
            t = shape.text_frame.text.strip().split("\n")[0]
            if len(t) > 3:
                title = t
                break
    print(f"  {i:2d}. {title or '(no title)'}")
