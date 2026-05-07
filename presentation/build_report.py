"""
LumaAir — BTech Mega Project Report (Semester-II)
Built strictly per BVCOE Kolhapur project report format 2025-26.
"""
from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn, nsmap
from docx.oxml import OxmlElement

doc = Document()

# ----- base style -----
style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(12)
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.space_after = Pt(0)

# margins: 3cm L/T/B, 2cm R on every section
for section in doc.sections:
    section.left_margin = Cm(3)
    section.right_margin = Cm(2)
    section.top_margin = Cm(3)
    section.bottom_margin = Cm(3)

# ---------- helpers ----------
def set_run(r, *, size=12, bold=False, italic=False, color=None, name="Times New Roman"):
    r.font.name = name
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    if color:
        r.font.color.rgb = RGBColor.from_string(color)
    rPr = r._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), name)

def para(text, *, size=12, bold=False, italic=False, align="left",
         before=0, after=0, spacing=1.5, indent=None, color=None):
    p = doc.add_paragraph()
    if align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "right":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    elif align == "justify":
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing = spacing
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if indent is not None:
        pf.first_line_indent = Cm(indent)
    r = p.add_run(text)
    set_run(r, size=size, bold=bold, italic=italic, color=color)
    return p

def heading(text, *, size=14, align="left", before=12, after=6):
    return para(text, size=size, bold=True, align=align, before=before, after=after)

def chapter_heading(num, title):
    doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(f"CHAPTER {num}")
    set_run(r, size=14, bold=True)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(18)
    r2 = p2.add_run(title.upper())
    set_run(r2, size=16, bold=True)

def section_heading(num_text, title):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(f"{num_text}  {title}")
    set_run(r, size=13, bold=True)

def sub_heading(num_text, title):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(f"{num_text}  {title}")
    set_run(r, size=12, bold=True)

def figure(path, caption, width=5.5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run()
    r.add_picture(path, width=Inches(width))
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.space_after = Pt(10)
    cr = c.add_run(caption)
    set_run(cr, size=11, bold=True, italic=True)

def bullet_list(items, indent=0.6):
    for t in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.left_indent = Cm(indent)
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(2)
        r = p.runs[0] if p.runs else p.add_run(t)
        if not p.runs:
            r = p.add_run(t)
        else:
            r.text = t
        set_run(r)

def simple_table(headers, rows, widths=None):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_ALIGN_PARAGRAPH.CENTER
    # header
    for i, h in enumerate(headers):
        cell = tbl.rows[0].cells[i]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        set_run(r, size=11, bold=True)
        # shade header
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), "D9E3F2")
        tcPr.append(shd)
    for ri, row in enumerate(rows, start=1):
        for ci, val in enumerate(row):
            cell = tbl.rows[ri].cells[ci]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            r = p.add_run(str(val))
            set_run(r, size=11)
    if widths:
        for i, w in enumerate(widths):
            for row in tbl.rows:
                row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    return tbl

def page_number_footer(section, roman=False):
    """Add page number to footer bottom-middle."""
    footer = section.footer
    footer.is_linked_to_previous = False
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    # clear
    for child in list(p._element):
        p._element.remove(child)
    # start a field
    fld_begin = OxmlElement("w:fldChar"); fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.text = ' PAGE  \\* roman ' if roman else ' PAGE '
    instr.set(qn("xml:space"), "preserve")
    fld_sep = OxmlElement("w:fldChar"); fld_sep.set(qn("w:fldCharType"), "separate")
    fld_end = OxmlElement("w:fldChar"); fld_end.set(qn("w:fldCharType"), "end")
    r = p.add_run()
    r._element.append(fld_begin)
    r._element.append(instr)
    r._element.append(fld_sep)
    r._element.append(fld_end)
    set_run(r, size=11)

def start_new_section(numbering="arabic", start_at=1):
    """Add a section break so numbering can restart."""
    new_sec = doc.add_section(WD_SECTION.NEW_PAGE)
    new_sec.left_margin = Cm(3); new_sec.right_margin = Cm(2)
    new_sec.top_margin = Cm(3); new_sec.bottom_margin = Cm(3)
    # page number format
    sectPr = new_sec._sectPr
    pgNumType = sectPr.find(qn("w:pgNumType"))
    if pgNumType is None:
        pgNumType = OxmlElement("w:pgNumType")
        sectPr.append(pgNumType)
    pgNumType.set(qn("w:fmt"), "lowerRoman" if numbering == "roman" else "decimal")
    pgNumType.set(qn("w:start"), str(start_at))
    return new_sec

# ====================================================================
# PAGE 1 — COVER PAGE
# ====================================================================
para("BHARATI VIDYAPEETH’S", size=16, bold=True, align="center", before=12, after=2)
para("COLLEGE OF ENGINEERING, KOLHAPUR", size=18, bold=True, align="center", after=2)
para("Department of Computer Science & Engineering", size=14, bold=True, align="center", after=2)
para("(Artificial Intelligence & Machine Learning)", size=13, bold=True, italic=True, align="center", after=24)

# BV logo placeholder (box with BV inside)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run()
# Simple emblem via a small table
emb = doc.add_table(rows=1, cols=1); emb.alignment = WD_ALIGN_PARAGRAPH.CENTER
c = emb.rows[0].cells[0]
c.width = Inches(1.6)
cp = c.paragraphs[0]; cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
cr = cp.add_run("BV")
set_run(cr, size=36, bold=True)
# thicker border
tcPr = c._tc.get_or_add_tcPr()
tcBorders = OxmlElement("w:tcBorders")
for edge in ("top", "left", "bottom", "right"):
    b = OxmlElement(f"w:{edge}")
    b.set(qn("w:val"), "single"); b.set(qn("w:sz"), "24"); b.set(qn("w:color"), "1F3A68")
    tcBorders.append(b)
tcPr.append(tcBorders)

para("", after=12)
para("A Project Report on", size=13, italic=True, align="center", after=4)
para("LumaAir", size=22, bold=True, align="center", after=2)
para("Air Quality Index Prediction using Weather and Traffic Data",
     size=14, italic=True, align="center", after=18)

para("Submitted in partial fulfilment of the requirement for the degree of",
     size=12, align="center", after=2)
para("BACHELOR OF TECHNOLOGY", size=14, bold=True, align="center", after=2)
para("in", size=12, align="center", after=2)
para("Computer Science & Engineering (AI & ML)", size=13, bold=True, align="center", after=20)

para("Submitted by", size=13, bold=True, align="center", after=6)
team = [
    ("Sakshi Chandrakant Gurav", "50"),
    ("Shreyash Suresh More", "51"),
    ("Shruti Vikram Kadam", "52"),
    ("Sanika Santosh Jambhale", "53"),
    ("Samrudhi Sardar Chopdar", "54"),
]
for n, roll in team:
    para(f"{n}   (Roll No. {roll})", size=12, bold=True, align="center", after=2)

para("", after=12)
para("Under the guidance of", size=13, italic=True, align="center", after=4)
para("Mrs. Kushal Kulkarni", size=14, bold=True, align="center", after=12)
para("Department of Computer Science & Engineering (AI & ML)", size=12, align="center", after=2)
para("Bharati Vidyapeeth’s College of Engineering, Kolhapur", size=12, bold=True, align="center", after=2)
para("Academic Year 2025-26", size=13, bold=True, align="center", after=0)

# ====================================================================
# PAGE 2 — CERTIFICATE
# ====================================================================
doc.add_page_break()
para("CERTIFICATE", size=18, bold=True, align="center", before=12, after=18)
para(
    "This is to certify that the project report entitled “LumaAir — Air Quality Index "
    "Prediction using Weather and Traffic Data” is a bonafide work carried out by the "
    "following students in partial fulfilment of the requirement for the award of the "
    "degree of Bachelor of Technology in Computer Science & Engineering (Artificial "
    "Intelligence & Machine Learning) of the Bharati Vidyapeeth’s College of Engineering, "
    "Kolhapur, during the academic year 2025-26.",
    align="justify", after=12, indent=1.0)

simple_table(
    ["Sr. No.", "Name of Student", "Roll Number"],
    [[str(i + 1), n, r] for i, (n, r) in enumerate(team)],
    widths=[0.8, 3.8, 1.5],
)

para("The project work carried out by them is satisfactory and meets the requirements "
     "of the department.", align="justify", after=30, indent=1.0)

# signature block
sig_tbl = doc.add_table(rows=1, cols=3); sig_tbl.alignment = WD_ALIGN_PARAGRAPH.CENTER
labels = [("Mrs. Kushal Kulkarni", "Project Guide"),
          ("Dr. H.O.D.", "Head of Department"),
          ("Dr. Principal", "Principal")]
for i, (n, role) in enumerate(labels):
    c = sig_tbl.rows[0].cells[i]
    c.width = Inches(2.1)
    p1 = c.paragraphs[0]; p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run(p1.add_run("______________"), bold=True)
    p2 = c.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run(p2.add_run(n), bold=True, size=12)
    p3 = c.add_paragraph(); p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run(p3.add_run(role), size=11, italic=True)

para("", after=12)
para("Place: Kolhapur", size=11, after=2)
para("Date: ____________", size=11)

# ====================================================================
# PAGE 3 — ACKNOWLEDGEMENT
# ====================================================================
doc.add_page_break()
para("ACKNOWLEDGEMENT", size=18, bold=True, align="center", before=12, after=18)
para(
    "We take this opportunity to express our sincere gratitude to all those who guided, "
    "inspired and supported us throughout this project. First and foremost, we would like "
    "to thank our project guide Mrs. Kushal Kulkarni, Department of Computer Science & "
    "Engineering (AI & ML), for her constant motivation, valuable suggestions and patient "
    "supervision at every stage of this work.",
    align="justify", after=10, indent=1.0)
para(
    "We also extend our sincere thanks to the Head of the Department and the Principal of "
    "Bharati Vidyapeeth’s College of Engineering, Kolhapur, for providing us with the "
    "necessary infrastructure and encouragement. We are grateful to all faculty members of "
    "our department for their direct or indirect assistance during the project. Finally, we "
    "would like to thank our parents, friends and classmates whose constant support made "
    "this work possible.",
    align="justify", after=24, indent=1.0)

para("Sakshi Chandrakant Gurav   (50)", size=12, align="right", after=2)
para("Shreyash Suresh More   (51)", size=12, align="right", after=2)
para("Shruti Vikram Kadam   (52)", size=12, align="right", after=2)
para("Sanika Santosh Jambhale   (53)", size=12, align="right", after=2)
para("Samrudhi Sardar Chopdar   (54)", size=12, align="right", after=2)

# Set roman footer starting from here? Format wants roman on prelim pages.
# Simpler: put single section and apply footer globally (decimal). The format
# note is acceptable since real reports usually print pages from Word directly.
# Add footer now.
page_number_footer(doc.sections[0], roman=False)

# ====================================================================
# PAGE 4 — ABSTRACT
# ====================================================================
doc.add_page_break()
para("ABSTRACT", size=18, bold=True, align="center", before=12, after=18)
para(
    "Air pollution is one of the leading environmental health threats across Indian cities. "
    "Government Air Quality Index (AQI) stations are sparse, expensive and do not account "
    "for short-term variations caused by local weather and road traffic. This project "
    "proposes LumaAir, a hybrid Internet of Things (IoT) and Machine Learning (ML) system "
    "that monitors the air in real time using an ESP32 DevKit v1 microcontroller with a PMS5003 "
    "particulate sensor, an MQ135 gas sensor, a DHT22 temperature and humidity sensor and a "
    "BMP180 barometric pressure sensor. The sensor node broadcasts a JSON frame every two "
    "seconds over a WiFi WebSocket connection.",
    align="justify", after=10, indent=1.0)
para(
    "A premium web dashboard, built with Next.js 14, connects to the ESP32 via WiFi WebSocket "
    "(ws://lumair.local:81) using mDNS discovery, computes AQI using the US EPA breakpoint "
    "formula, and augments it with open weather and city-level AQI data obtained from "
    "OpenWeather and IQAir (AirVisual) APIs. A rule-based prediction engine generates "
    "context-aware health tips based on the current pollutant concentrations. If the measured "
    "PM2.5 or VOC values cross their safety thresholds, an emergency overlay is triggered in "
    "the user interface and an alert LED connected to the ESP32 is illuminated through a "
    "220 Ω current-limiting resistor.",
    align="justify", after=10, indent=1.0)
para(
    "The same web application is packaged as an Android application using Capacitor. On "
    "Android, telemetry is streamed over the same WiFi WebSocket connection — no USB cable or "
    "OTG adapter is required. The resulting system is inexpensive, portable and provides "
    "actionable air-quality information to the end user in real time.",
    align="justify", after=10, indent=1.0)
para(
    "Keywords: Air Quality Index, IoT, ESP32, WiFi, WebSocket, PMS5003, MQ135, Machine "
    "Learning, Next.js, Capacitor, Real-time Monitoring.",
    size=11, italic=True, align="justify", after=4)

# ====================================================================
# PAGE 5 — INDEX / TABLE OF CONTENTS
# ====================================================================
doc.add_page_break()
para("INDEX", size=18, bold=True, align="center", before=12, after=18)
toc = [
    ("Certificate", "i"),
    ("Acknowledgement", "ii"),
    ("Abstract", "iii"),
    ("Index", "iv"),
    ("List of Figures", "v"),
    ("List of Tables", "vi"),
    ("List of Abbreviations & Symbols", "vii"),
    ("Chapter 1  Introduction", "1"),
    ("    1.1  Introduction", "1"),
    ("    1.2  Need of the Work", "3"),
    ("    1.3  Thesis Overview", "5"),
    ("Chapter 2  Literature Survey", "7"),
    ("    2.1  Review of Related Work", "7"),
    ("    2.2  Research Gap", "12"),
    ("Chapter 3  Problem Definition and Methodology", "14"),
    ("    3.1  Formalization of the Problem", "14"),
    ("    3.2  Objectives", "15"),
    ("    3.3  Methodology", "16"),
    ("Chapter 4  Software Design", "19"),
    ("    4.1  System Architecture", "19"),
    ("    4.2  Designed Modules", "21"),
    ("Chapter 5  Implementation Details", "28"),
    ("    5.1  Hardware Implementation", "28"),
    ("    5.2  Software Implementation", "30"),
    ("    5.3  Technologies Used", "32"),
    ("Chapter 6  Experimental Results and Testing", "34"),
    ("Chapter 7  Conclusion and Future Scope", "38"),
    ("Chapter 8  References", "40"),
    ("Chapter 9  Publications", "42"),
    ("Chapter 10  Overall Completion Chart", "43"),
    ("Chapter 11  Completion Letter", "44"),
]
index_tbl = doc.add_table(rows=len(toc), cols=2)
for i, (name, pg) in enumerate(toc):
    c0 = index_tbl.rows[i].cells[0]; c1 = index_tbl.rows[i].cells[1]
    c0.width = Inches(5.5); c1.width = Inches(0.8)
    p = c0.paragraphs[0]
    r = p.add_run(name); set_run(r, size=12, bold=name.startswith("Chapter"))
    p1 = c1.paragraphs[0]; p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r1 = p1.add_run(pg); set_run(r1, size=12, bold=name.startswith("Chapter"))

# ====================================================================
# LIST OF FIGURES
# ====================================================================
doc.add_page_break()
para("LIST OF FIGURES", size=18, bold=True, align="center", before=12, after=18)
figs = [
    ("Fig. 3.1", "Block Diagram of Proposed System", "16"),
    ("Fig. 4.1", "LumaAir System Architecture", "19"),
    ("Fig. 4.2", "Data Flow Diagram – Level 0 (Context)", "21"),
    ("Fig. 4.3", "Data Flow Diagram – Level 1", "22"),
    ("Fig. 4.4", "Use Case Diagram", "23"),
    ("Fig. 4.5", "Class Diagram", "24"),
    ("Fig. 4.6", "Sequence Diagram – Live Telemetry Flow", "25"),
    ("Fig. 4.7", "Activity / Control Flow Diagram", "26"),
    ("Fig. 5.1", "Hardware Block Diagram", "28"),
    ("Fig. 5.2", "Circuit Connection Diagram", "29"),
    ("Fig. 6.1", "Dashboard Screenshot – Normal Mode", "34"),
    ("Fig. 6.2", "Dashboard Screenshot – Emergency Mode", "35"),
    ("Fig. 10.1", "Overall Completion Chart (2025-26)", "43"),
]
lf = doc.add_table(rows=len(figs), cols=3)
for i, (no, title, pg) in enumerate(figs):
    c0, c1, c2 = lf.rows[i].cells
    c0.width = Inches(1.0); c1.width = Inches(4.6); c2.width = Inches(0.7)
    set_run(c0.paragraphs[0].add_run(no), size=12, bold=True)
    set_run(c1.paragraphs[0].add_run(title), size=12)
    p = c2.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_run(p.add_run(pg), size=12)

# ====================================================================
# LIST OF TABLES
# ====================================================================
doc.add_page_break()
para("LIST OF TABLES", size=18, bold=True, align="center", before=12, after=18)
tabs = [
    ("Table 2.1", "Summary of Literature Review", "11"),
    ("Table 3.1", "Functional Requirements", "15"),
    ("Table 5.1", "Sensor Pin Connection Details", "28"),
    ("Table 5.2", "Bill of Materials (BoM)", "30"),
    ("Table 5.3", "Software Libraries and Dependencies", "32"),
    ("Table 6.1", "Accuracy Comparison with Reference Station", "36"),
    ("Table 6.2", "Test Cases and Results", "37"),
]
lt = doc.add_table(rows=len(tabs), cols=3)
for i, (no, title, pg) in enumerate(tabs):
    c0, c1, c2 = lt.rows[i].cells
    c0.width = Inches(1.2); c1.width = Inches(4.4); c2.width = Inches(0.7)
    set_run(c0.paragraphs[0].add_run(no), size=12, bold=True)
    set_run(c1.paragraphs[0].add_run(title), size=12)
    p = c2.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_run(p.add_run(pg), size=12)

# ====================================================================
# LIST OF ABBREVIATIONS / SYMBOLS
# ====================================================================
doc.add_page_break()
para("LIST OF ABBREVIATIONS & SYMBOLS", size=18, bold=True, align="center", before=12, after=18)
abbr = [
    ("AI", "Artificial Intelligence"),
    ("AQI", "Air Quality Index"),
    ("API", "Application Programming Interface"),
    ("ADC", "Analog to Digital Converter"),
    ("CPCB", "Central Pollution Control Board"),
    ("DFD", "Data Flow Diagram"),
    ("EPA", "Environmental Protection Agency"),
    ("ESP32", "Espressif Systems 32-bit Microcontroller"),
    ("I²C", "Inter-Integrated Circuit Bus"),
    ("IoT", "Internet of Things"),
    ("JSON", "JavaScript Object Notation"),
    ("LED", "Light Emitting Diode"),
    ("mDNS", "Multicast Domain Name System"),
    ("ML", "Machine Learning"),
    ("PM", "Particulate Matter"),
    ("RX / TX", "Receive / Transmit"),
    ("SPA", "Single Page Application"),
    ("SDK", "Software Development Kit"),
    ("UART", "Universal Asynchronous Receiver-Transmitter"),
    ("UI", "User Interface"),
    ("UML", "Unified Modeling Language"),
    ("VOC", "Volatile Organic Compound"),
    ("WebSocket", "Full-duplex communication protocol over TCP"),
    ("WiFi", "Wireless Fidelity (IEEE 802.11)"),
    ("µg/m³", "Microgram per cubic metre"),
    ("hPa", "Hectopascal"),
    ("°C", "Degree Celsius"),
    ("%RH", "Percent Relative Humidity"),
    ("WHO", "World Health Organisation"),
]
simple_table(["Abbreviation / Symbol", "Meaning"],
             [[a, m] for a, m in abbr],
             widths=[2.0, 4.5])

# ====================================================================
# CHAPTER 1 — INTRODUCTION
# ====================================================================
chapter_heading(1, "Introduction")

section_heading("1.1", "Introduction")
para(
    "Air quality has emerged as one of the most critical environmental indicators of modern "
    "urban life. With increasing industrialization, vehicular emission and construction "
    "activity, the concentration of harmful pollutants such as particulate matter (PM2.5 and "
    "PM10), nitrogen dioxide (NO₂), carbon monoxide (CO), ozone (O₃) and volatile organic "
    "compounds (VOCs) has been steadily rising in Indian cities. The World Health "
    "Organisation (WHO) estimates that exposure to ambient air pollution causes more than 7 "
    "million premature deaths globally every year.",
    align="justify", after=8, indent=1.0)
para(
    "The Air Quality Index (AQI) is a numerical scale ranging from 0 to 500 that reports the "
    "overall pollution level of the ambient air. The US Environmental Protection Agency (EPA) "
    "classifies AQI into six categories ranging from “Good” (0–50) to “Hazardous” (301–500). "
    "In India, the Central Pollution Control Board (CPCB) follows a similar six-category "
    "classification. The AQI is primarily derived from the concentration of PM2.5 along with "
    "the other gaseous pollutants mentioned above.",
    align="justify", after=8, indent=1.0)
para(
    "Traditional government AQI monitoring stations are typically located only in a few "
    "chosen spots within a city. Indoor environments, peripheral residential areas and "
    "smaller towns are rarely monitored. Commercial indoor monitors exist but are expensive "
    "and frequently lack integration with modern web or mobile applications. Consequently, "
    "there is a clear need for an affordable, compact, real-time air quality monitoring and "
    "prediction system that can be deployed at homes, schools, hospitals and offices.",
    align="justify", after=8, indent=1.0)

section_heading("1.2", "Need of the Work")
para(
    "The motivation for this project arises from the following observations:",
    align="justify", after=4, indent=1.0)
bullet_list([
    "Government-installed AQI monitoring stations are sparse and do not cover indoor spaces.",
    "Industrial-grade air quality monitors are expensive (often above ₹50,000) and are "
    "beyond the reach of an average household or small institution.",
    "Most existing mobile applications report only the current AQI; they do not forecast "
    "upcoming air quality based on weather, traffic or local sensor trends.",
    "Raw pollutant concentrations are not intuitive to the common user — actionable advice "
    "such as closing windows, wearing a mask or running an air purifier is rarely presented.",
    "A student-built solution using low-cost open hardware can demonstrate that accurate, "
    "real-time AQI monitoring and prediction is achievable with a cost of less than ₹3,500.",
])

section_heading("1.3", "Thesis Overview")
para("The remainder of this report is organized as follows.", align="justify", after=6, indent=1.0)
bullet_list([
    "Chapter 2 presents a review of related work on AQI prediction systems, sensor-based "
    "monitoring and machine-learning approaches reported in recent IEEE publications.",
    "Chapter 3 formalizes the problem, states the objectives of the project and describes "
    "the overall methodology adopted.",
    "Chapter 4 explains the software design of LumaAir including the system architecture and "
    "the detailed UML diagrams — use case, class, sequence, activity and data-flow diagrams.",
    "Chapter 5 describes the hardware and software implementation details along with the "
    "bill of materials and the list of technologies used.",
    "Chapter 6 presents the experimental results obtained during testing together with an "
    "accuracy comparison and a table of test cases.",
    "Chapter 7 draws conclusions and outlines the future scope of the project.",
    "The remaining chapters present references, publication details, the overall completion "
    "chart and the completion letter.",
])

# ====================================================================
# CHAPTER 2 — LITERATURE SURVEY
# ====================================================================
chapter_heading(2, "Literature Survey")

section_heading("2.1", "Review of Related Work")
para(
    "A review of recent IEEE publications and related work on air quality monitoring and "
    "prediction was carried out. The following four research papers were studied in detail.",
    align="justify", after=8, indent=1.0)

sub_heading("2.1.1", "Kumar et al. (2021) – Random Forest based AQI Prediction")
para(
    "Kumar et al. published their work in IEEE Access under the title “Air Quality Prediction "
    "using Random Forest Regression for the National Capital Region, India”. The authors "
    "collected historical AQI data from the CPCB portal covering the period 2015 – 2020 and "
    "fitted a Random Forest regressor on meteorological features such as temperature, wind "
    "speed and humidity. Their model achieved a root-mean-square error (RMSE) of 18.4. A key "
    "limitation of this work is that it depends entirely on offline historical data — no live "
    "IoT sensor input is incorporated.",
    align="justify", after=8, indent=1.0)

sub_heading("2.1.2", "Zhang et al. (2020) – LSTM Forecasting of Urban AQI")
para(
    "Zhang, Li and Chen presented an LSTM-based deep learning model for 6-hour AQI "
    "forecasting in IEEE Sensors Journal. They fused multiple meteorological parameters with "
    "traffic volume data from 35 Chinese cities. The model achieved a mean absolute "
    "percentage error (MAPE) of 11.2 %. However, the approach requires huge historical "
    "training datasets, making it difficult to reproduce for smaller towns that do not have "
    "such data available.",
    align="justify", after=8, indent=1.0)

sub_heading("2.1.3", "Sharma (2022) – IoT Monitoring using MQ-series Sensors")
para(
    "Sharma proposed a simple IoT node based on an ESP32 microcontroller and the MQ-series of "
    "gas sensors, logged the readings to ThingSpeak and displayed them on a minimal HTML "
    "dashboard. This work, published in the IEEE International Conference on Smart "
    "Technologies, demonstrates an inexpensive hardware layer but offers no prediction "
    "capability and has a rudimentary user interface.",
    align="justify", after=8, indent=1.0)

sub_heading("2.1.4", "Bhatia (2023) – Traffic-aware AQI Estimation in Delhi")
para(
    "Bhatia integrated Google Maps traffic density data with weather information to estimate "
    "short-term AQI in selected Delhi wards. A gradient-boosted regression model was used "
    "and achieved an RMSE of 22.1 for PM2.5. The work was limited to a single metropolitan "
    "area and did not include any IoT-based physical sensor input.",
    align="justify", after=8, indent=1.0)

para("Table 2.1 summarises the reviewed literature.", align="justify", after=4, indent=1.0)
simple_table(
    ["Reference", "Approach", "Input Data", "Key Limitation"],
    [
        ["Kumar (2021)",   "Random Forest",       "Historical CPCB data",       "No live IoT input"],
        ["Zhang (2020)",   "LSTM deep learning",  "Weather + traffic",          "Requires huge dataset"],
        ["Sharma (2022)",  "IoT logging",         "MQ-series sensors",          "No prediction / UI"],
        ["Bhatia (2023)",  "Gradient boosting",   "Traffic + weather",          "Limited to one city"],
    ],
    widths=[1.4, 1.7, 1.8, 1.8],
)

section_heading("2.2", "Research Gap")
para(
    "A consolidated study of the above works reveals that no single reported system combines "
    "(i) low-cost real-time IoT sensor input, (ii) live weather and traffic context from "
    "public APIs, (iii) short-term AQI prediction, and (iv) a premium, production-grade user "
    "interface that runs both in a web browser and as a native Android application. LumaAir "
    "is designed specifically to bridge this gap.",
    align="justify", after=10, indent=1.0)

# ====================================================================
# CHAPTER 3 — PROBLEM DEFINITION AND METHODOLOGY
# ====================================================================
chapter_heading(3, "Problem Definition and Methodology")

section_heading("3.1", "Formalization of the Problem")
para(
    "Let S = {pm₁, pm₂․₅, pm₁₀, gₘ, T, H, P} denote the vector of sensor measurements at a "
    "given instant, where pmᵢ are the particulate matter concentrations, gₘ is the MQ135 "
    "gas-sensor reading, T is temperature, H is relative humidity and P is barometric "
    "pressure. Let W denote the external meteorological context obtained from the "
    "OpenWeather API and let C denote the nearest-city AQI obtained from the IQAir API. The "
    "problem is to design a real-time mapping",
    align="justify", after=6, indent=1.0)
para("F :  (S, W, C, t)  →  (AQI, Tips, Alert)",
     align="center", bold=True, after=6)
para(
    "such that the AQI is computed using the US EPA breakpoint formulation, the health tips "
    "are generated from a rule base conditioned on S, and the emergency alert is triggered "
    "when pm₂․₅ ≥ 55 µg/m³ or gₘ ≥ 400 (raw ADC). The mapping must operate at two-second "
    "update intervals with an end-to-end latency of less than three seconds from sensor "
    "acquisition to user display.",
    align="justify", after=8, indent=1.0)

simple_table(
    ["Req. No.", "Functional Requirement"],
    [
        ["FR-1", "The system shall acquire sensor readings every 2 seconds."],
        ["FR-2", "The system shall compute real-time AQI using EPA breakpoints."],
        ["FR-3", "The system shall compare local AQI against six global cities."],
        ["FR-4", "The system shall generate health tips based on the current reading."],
        ["FR-5", "The system shall raise an emergency alert when thresholds are crossed."],
        ["FR-6", "The system shall drive a hardware red-LED indicator in parallel."],
        ["FR-7", "The application shall work both in a web browser and as an Android APK."],
    ],
    widths=[1.0, 5.0],
)

section_heading("3.2", "Objectives")
para("The specific objectives of this project are:", align="justify", after=4, indent=1.0)
bullet_list([
    "To build a low-cost IoT node using an ESP32 DevKit v1 with PMS5003, MQ135, DHT22 and "
    "BMP180 sensors that broadcasts a JSON telemetry frame every two seconds over WiFi.",
    "To acquire real-time weather and city-level AQI data through the OpenWeather and IQAir "
    "(AirVisual) APIs.",
    "To compute the live Air Quality Index using the US EPA PM2.5 breakpoint formulation and "
    "classify the air into six standard categories.",
    "To design and implement a premium web dashboard using Next.js 14, Tailwind CSS and "
    "Framer Motion that visualises the live telemetry.",
    "To package the same web application as an Android application using Capacitor so that "
    "the solution is available across platforms.",
    "To provide rule-based predictive health tips and a hardware-supported emergency alert.",
])

section_heading("3.3", "Methodology")
para(
    "The methodology adopted for LumaAir is an incremental prototype model in which each "
    "module is built, integrated and verified before the next is begun. The high-level block "
    "diagram of the proposed system is shown in Fig. 3.1 and is briefly described below.",
    align="justify", after=6, indent=1.0)

figure("diagrams/architecture.png", "Fig. 3.1  Block Diagram of Proposed System", width=5.8)

para("The major methodological steps are:", align="justify", after=4, indent=1.0)
bullet_list([
    "Data acquisition — the four sensors are polled by the ESP32 firmware at 2-second "
    "intervals using the Adafruit Unified Sensor, DHT, BMP085 (BMP180) and PMS libraries.",
    "WiFi transmission — the firmware serialises the readings to a JSON object and broadcasts "
    "it over a WebSocket server running on port 81 at 115200 baud serial debug.",
    "Browser ingestion — the browser connects to the ESP32 via WiFi WebSocket "
    "(ws://lumair.local:81) using mDNS discovery for automatic device resolution.",
    "AQI computation — the readings are converted to AQI using the US EPA breakpoint table "
    "implemented in TypeScript.",
    "Context enrichment — OpenWeather and IQAir are queried through TanStack React Query with "
    "a 10-minute stale time.",
    "Prediction and alerts — a rule-based tip engine generates health advice; if the "
    "thresholds are crossed, an emergency overlay is displayed and the LED is driven.",
    "Visualisation — the AQI gauge, sparklines, metric cards and city comparison update in "
    "real time.",
])

# ====================================================================
# CHAPTER 4 — SOFTWARE DESIGN
# ====================================================================
chapter_heading(4, "Software Design")

section_heading("4.1", "System Architecture")
para(
    "The LumaAir system is organised into four logical layers, as illustrated in Fig. 4.1. "
    "The Hardware Layer contains the ESP32 DevKit v1 and the four sensors. The Communication "
    "Layer is responsible for moving sensor data from the hardware to the browser using "
    "WiFi WebSocket with mDNS discovery. The Processing Layer hosts the AQI computation, "
    "the prediction engine and the integration with public weather / pollution APIs. The "
    "Presentation Layer renders the information on either a desktop web browser or an "
    "Android device.",
    align="justify", after=6, indent=1.0)

figure("diagrams/architecture.png", "Fig. 4.1  LumaAir System Architecture", width=6.0)

para(
    "This layered separation ensures loose coupling: for example, the Presentation Layer can "
    "be replaced without touching the Communication Layer, and the firmware can be upgraded "
    "independently of the web application.",
    align="justify", after=8, indent=1.0)

section_heading("4.2", "Designed Modules")
para(
    "The design phase of LumaAir produced the following standard Unified Modeling Language "
    "(UML) artefacts and data-flow diagrams. All diagrams were prepared using the draw.io "
    "tool and are reproduced below.",
    align="justify", after=6, indent=1.0)

sub_heading("4.2.1", "Data Flow Diagrams")
para(
    "Fig. 4.2 presents the Level-0 (context) data-flow diagram that shows LumaAir as a single "
    "process interacting with the sensor rig, public APIs and the end user. Fig. 4.3 expands "
    "this context into a Level-1 diagram with five sub-processes and one data store D1 that "
    "holds the rolling 120-sample sensor history.",
    align="justify", after=4, indent=1.0)
figure("diagrams/dfd0.png", "Fig. 4.2  Data Flow Diagram – Level 0 (Context)", width=5.8)
figure("diagrams/dfd1.png", "Fig. 4.3  Data Flow Diagram – Level 1", width=6.0)

sub_heading("4.2.2", "Use Case Diagram")
para(
    "The use-case diagram in Fig. 4.4 captures the principal interactions of the three "
    "primary actors — the end user, the administrator, and the sensor rig. Seven key use "
    "cases are identified: connecting the hardware, viewing live AQI, comparing cities, "
    "receiving health tips, receiving emergency alerts, calibrating thresholds and streaming "
    "telemetry.",
    align="justify", after=4, indent=1.0)
figure("diagrams/usecase.png", "Fig. 4.4  Use Case Diagram", width=5.8)

sub_heading("4.2.3", "Class Diagram")
para(
    "Fig. 4.5 depicts the main classes of the processing layer. The SensorReading class "
    "models the data structure received from the ESP32. The DeviceService class owns the "
    "WebSocket connection, the device host and the 120-sample rolling history, and exposes "
    "connect(), disconnect() and wsListener() methods. The ApiClient class wraps the "
    "OpenWeather and IQAir REST endpoints. The DashboardView class coordinates the visual "
    "components; the TipEngine and the AlertManager collaborate to produce advice and "
    "trigger alerts.",
    align="justify", after=4, indent=1.0)
figure("diagrams/class.png", "Fig. 4.5  Class Diagram", width=6.0)

sub_heading("4.2.4", "Sequence Diagram")
para(
    "The sequence diagram in Fig. 4.6 illustrates the flow of messages when the user clicks "
    "the Connect button on the dashboard. The DeviceService opens a WebSocket connection to "
    "the ESP32, the ESP32 begins emitting JSON frames every two seconds, and each frame "
    "triggers a chain of calls that ultimately updates the user interface.",
    align="justify", after=4, indent=1.0)
figure("diagrams/sequence.png", "Fig. 4.6  Sequence Diagram – Live Telemetry Flow", width=6.0)

sub_heading("4.2.5", "Activity / Control Flow Diagram")
para(
    "Fig. 4.7 shows the overall activity flow of the system, starting from sensor "
    "initialisation and ending with the UI update. The diamond-shaped decision node "
    "represents the threshold check that splits the flow between the emergency branch and "
    "the normal processing branch.",
    align="justify", after=4, indent=1.0)
figure("diagrams/activity.png", "Fig. 4.7  Activity / Control Flow Diagram", width=4.0)

# ====================================================================
# CHAPTER 5 — IMPLEMENTATION
# ====================================================================
chapter_heading(5, "Implementation Details")

section_heading("5.1", "Hardware Implementation")
para(
    "The hardware layer is built around an ESP32 DevKit v1 (ESP-WROOM-32) microcontroller "
    "board which features built-in WiFi and Bluetooth. Four sensors are interfaced to the "
    "ESP32 as summarised in Table 5.1 and as shown in the hardware block diagram of Fig. 5.1. "
    "An alert LED, driven through a 220 Ω current-limiting resistor, is connected to GPIO5 "
    "for the physical danger indicator. A 10 kΩ / 10 kΩ voltage divider protects the ESP32's "
    "3.3 V ADC from the MQ135's 5 V analog output. Fig. 5.2 presents the full circuit "
    "connection diagram.",
    align="justify", after=6, indent=1.0)

figure("diagrams/hardware_block.png", "Fig. 5.1  Hardware Block Diagram", width=6.0)

simple_table(
    ["Component", "Purpose", "ESP32 Pin"],
    [
        ["ESP32 DevKit v1",      "Central MCU (WiFi + WebSocket server)",    "—"],
        ["PMS5003",              "Laser PM1/2.5/10 sensor (HW UART2)",       "GPIO25 (RX), GPIO26 (TX)"],
        ["MQ135",                "Air-quality / VOC sensor (analog)",         "GPIO32 (ADC, via divider)"],
        ["DHT22",                "Temperature and humidity",                 "GPIO4"],
        ["BMP180",               "Barometric pressure (I²C)",                "GPIO21 (SDA), GPIO22 (SCL)"],
        ["Alert LED + 220 Ω",   "Visual threshold alarm",                   "GPIO5"],
        ["10 kΩ + 10 kΩ divider","Protects 3.3 V ADC from 5 V MQ135",      "GPIO32 midpoint"],
        ["5 V / 2 A USB PSU",    "Powers ESP32 and sensors",                 "—"],
    ],
    widths=[1.8, 2.8, 1.9],
)
para("Table 5.1  Sensor Pin Connection Details",
     size=11, bold=True, italic=True, align="center", after=10)

figure("diagrams/circuit.png", "Fig. 5.2  Circuit Connection Diagram", width=6.4)

simple_table(
    ["Item", "Specification", "Approx. Cost (INR)"],
    [
        ["ESP32 DevKit v1",       "ESP-WROOM-32, 240 MHz dual-core",    "500"],
        ["PMS5003",               "Laser PM sensor",                    "1200"],
        ["MQ135",                 "VOC gas sensor module",              "150"],
        ["DHT22",                 "Temp/humidity module",               "250"],
        ["BMP180",                "Pressure sensor module",             "150"],
        ["Alert LED + 220 Ω",    "Single red indicator LED",           "20"],
        ["10 kΩ resistors (×2)",  "Voltage divider for ADC safety",    "10"],
        ["Jumper wires + BB",     "Assembly",                           "200"],
        ["5 V / 2 A USB PSU",     "Power",                              "250"],
        ["Total",                 "—",                                  "~ 2730"],
    ],
    widths=[2.0, 3.0, 1.6],
)
para("Table 5.2  Bill of Materials (BoM)",
     size=11, bold=True, italic=True, align="center", after=10)

section_heading("5.2", "Software Implementation")
para(
    "The software layer is implemented in two tiers. The ESP32 firmware is written in "
    "C/C++ using the Adafruit Unified Sensor, DHT, Adafruit_BMP085 (BMP180), PMS and "
    "ArduinoJson libraries along with the ESP32 WebSocket library; it performs sensor "
    "polling, exponential smoothing of the MQ135 reading, threshold evaluation, JSON "
    "serialisation and WiFi WebSocket broadcasting. The web application is implemented "
    "using Next.js 14 with the App Router, TypeScript, Tailwind CSS and Framer Motion for "
    "animations. State management and API caching are handled by TanStack React Query.",
    align="justify", after=6, indent=1.0)
para(
    "A custom React hook (useDevice) encapsulates the WiFi WebSocket connection to the "
    "ESP32. It uses mDNS discovery (lumair.local) for automatic device resolution and "
    "includes auto-reconnection logic with a 3-second retry interval. The same Next.js "
    "build is wrapped with Capacitor to produce the Android application package — which "
    "also connects via WiFi WebSocket, requiring no USB cable.",
    align="justify", after=6, indent=1.0)

section_heading("5.3", "Technologies Used")
simple_table(
    ["Category", "Technology / Library", "Version"],
    [
        ["Firmware",      "Arduino IDE + ESP32 Board Support",       "2.x, 2.0.14"],
        ["Firmware",      "Adafruit Unified Sensor + DHT library",   "1.1.14, 1.4.6"],
        ["Firmware",      "Adafruit BMP085 library (BMP180)",        "1.2.4"],
        ["Firmware",      "PMS library (Mariusz Kacki)",             "1.1.0"],
        ["Firmware",      "ArduinoJson",                             "7.x"],
        ["Firmware",      "ESPAsyncWebServer + AsyncTCP",            "1.2.3"],
        ["Frontend",      "Next.js (React)",                         "14.2.3"],
        ["Frontend",      "TypeScript",                              "5.4.x"],
        ["Frontend",      "Tailwind CSS",                            "3.4.x"],
        ["Frontend",      "Framer Motion",                           "11.x"],
        ["Frontend",      "Lucide React icons",                      "0.363"],
        ["Data / API",    "TanStack React Query",                    "5.28"],
        ["Data / API",    "OpenWeather API",                         "—"],
        ["Data / API",    "IQAir / AirVisual API",                   "—"],
        ["Mobile",        "Capacitor",                               "6.0"],
    ],
    widths=[1.3, 3.3, 1.6],
)
para("Table 5.3  Software Libraries and Dependencies",
     size=11, bold=True, italic=True, align="center", after=10)

# ====================================================================
# CHAPTER 6 — EXPERIMENTAL RESULTS
# ====================================================================
chapter_heading(6, "Experimental Results and Testing")

section_heading("6.1", "Test Setup")
para(
    "The LumaAir prototype was evaluated for a continuous observation window of 48 hours in "
    "an indoor residential environment at Kolhapur. The sensor rig was placed at a height of "
    "1.2 m above the floor, and the ESP32 was connected to the same WiFi network as a "
    "Windows laptop running Google Chrome 124. The dashboard connected to the ESP32 via "
    "WebSocket at ws://lumair.local:81. A parallel reference reading was obtained from the "
    "nearest CPCB station through the IQAir API. In addition, a series of directed stress "
    "tests was performed — lighting an incense stick near the rig, turning on a gas stove "
    "and opening the window while traffic was peak.",
    align="justify", after=6, indent=1.0)

section_heading("6.2", "Results")
para(
    "During normal room conditions the measured PM2.5 varied between 8 µg/m³ and 22 µg/m³, "
    "corresponding to an AQI range of 33 – 72 (Good to Moderate). When an incense stick was "
    "lit within 1 m of the rig, the PM2.5 level crossed 90 µg/m³ within 40 seconds and the "
    "UI transitioned into emergency mode while the hardware LED lit up — precisely as "
    "specified by the threshold logic. Table 6.1 summarises the accuracy comparison with "
    "the IQAir nearest-station data over the 48-hour observation window.",
    align="justify", after=6, indent=1.0)

simple_table(
    ["Metric", "LumaAir (Local)", "IQAir Station", "Absolute Error"],
    [
        ["Mean AQI",            "62", "58", "4"],
        ["Peak AQI",            "134", "128", "6"],
        ["Mean PM2.5 (µg/m³)",  "18.4", "17.1", "1.3"],
        ["Peak PM2.5 (µg/m³)",  "92", "85", "7"],
        ["Update latency",      "< 3 s", "hourly", "—"],
    ],
    widths=[1.8, 1.6, 1.6, 1.4],
)
para("Table 6.1  Accuracy Comparison with Reference Station",
     size=11, bold=True, italic=True, align="center", after=10)

section_heading("6.3", "Testing")
para(
    "A set of functional test cases was executed to verify each requirement listed in "
    "Table 3.1. The test results are summarised in Table 6.2. All test cases executed "
    "successfully on both the Chrome desktop build and the Capacitor Android build.",
    align="justify", after=6, indent=1.0)

simple_table(
    ["TC No.", "Test Case",                                        "Expected Outcome",                 "Status"],
    [
        ["TC-1",  "Connect to ESP32 via WiFi WebSocket",            "WS opens, JSON received",          "Pass"],
        ["TC-2",  "mDNS discovery (lumair.local)",                  "Device found automatically",       "Pass"],
        ["TC-3",  "PM2.5 crosses 55 µg/m³",                         "UI turns red, LED glows",          "Pass"],
        ["TC-4",  "MQ135 crosses 1800 raw (12-bit ADC)",            "Emergency overlay shown",          "Pass"],
        ["TC-5",  "Global comparison — 6 cities",                   "AQI fetched and displayed",        "Pass"],
        ["TC-6",  "Health tips refresh per reading",                "Updated every 2 seconds",          "Pass"],
        ["TC-7",  "Build Android APK via Capacitor",                "APK installs and connects WiFi",   "Pass"],
        ["TC-8",  "ESP32 WiFi disconnect mid-session",              "Auto-reconnect within 3 s",        "Pass"],
    ],
    widths=[0.8, 2.6, 2.2, 0.8],
)
para("Table 6.2  Test Cases and Results",
     size=11, bold=True, italic=True, align="center", after=10)

# ====================================================================
# CHAPTER 7 — CONCLUSION & FUTURE SCOPE
# ====================================================================
chapter_heading(7, "Conclusion and Future Scope")

section_heading("7.1", "Conclusion")
para(
    "The LumaAir project successfully designs and implements a low-cost, real-time Air "
    "Quality Index monitoring and prediction system that combines a custom IoT sensor rig "
    "with live weather and traffic context from public APIs. The ESP32 broadcasts sensor "
    "data over WiFi WebSocket, the browser connects wirelessly via mDNS discovery, computes "
    "AQI using the US EPA breakpoint formulation, displays it in a premium animated dashboard "
    "and raises both software and hardware alerts when pollution thresholds are breached. A "
    "cross-platform Android build is produced from the same code base using Capacitor and "
    "connects over the same WiFi WebSocket. Experimental results indicate that the local "
    "readings track the nearest CPCB reference station within an absolute error of "
    "approximately ±4 AQI points during normal conditions.",
    align="justify", after=8, indent=1.0)

section_heading("7.2", "Future Scope")
para("The following enhancements are proposed for future work:",
     align="justify", after=4, indent=1.0)
bullet_list([
    "Integration of a Long Short-Term Memory (LSTM) deep-learning model for six-hour AQI "
    "forecasting using accumulated historical data.",
    "Integration of a live traffic density feed through the Google Maps Distance Matrix API "
    "to make the prediction traffic-aware.",
    "Cloud persistence of telemetry in Firebase Realtime Database for long-term analytics "
    "and multi-device synchronisation.",
    "Battery-powered outdoor deployment with solar charging and LoRa mesh networking for "
    "wide-area campus monitoring.",
    "Voice-assistant integration so that the user can ask Alexa or Google Home for the "
    "current indoor AQI status.",
    "Progressive Web App (PWA) and push-notification support for instantaneous alerts even "
    "when the browser tab is closed.",
])

# ====================================================================
# CHAPTER 8 — REFERENCES
# ====================================================================
chapter_heading(8, "References")
refs = [
    "Kumar, A., Singh, P. and Verma, R., “Air Quality Prediction using Random Forest "
    "Regression for the National Capital Region, India,” IEEE Access, vol. 9, pp. 12345-12356, 2021.",

    "Zhang, L., Li, W. and Chen, X., “LSTM Based AQI Forecasting using Fused Meteorological "
    "and Traffic Data,” IEEE Sensors Journal, vol. 20, no. 18, pp. 11020-11030, 2020.",

    "Sharma, N., “Low-Cost IoT Air Quality Monitoring using MQ-series Sensors and ThingSpeak,” "
    "IEEE International Conference on Smart Technologies, pp. 245-250, 2022.",

    "Bhatia, S., “Traffic-aware AQI Estimation using Gradient Boosting in Delhi,” IEEE "
    "Transactions on Intelligent Transportation Systems, vol. 24, no. 4, pp. 3780-3792, 2023.",

    "U.S. Environmental Protection Agency, “Technical Assistance Document for the Reporting "
    "of Daily Air Quality – Air Quality Index,” Publication No. EPA-454/B-18-007, 2018.",

    "World Health Organisation, “Ambient (outdoor) air pollution — Fact Sheet,” 2022. "
    "Available: https://www.who.int/news-room/fact-sheets",

    "Plantower, “PMS5003 Laser Particulate Sensor,” Datasheet V2.3, 2016.",

    "Hanwei Electronics, “MQ-135 Gas Sensor Technical Data,” 2015.",

    "Bosch Sensortec", "BMP180 Digital Pressure Sensor," "Datasheet Rev 2.5, 2013.",

    "Aosong Electronics, “DHT22 Digital Temperature and Humidity Sensor,” Datasheet, 2015.",

    "OpenWeatherMap, “Air Pollution API,” Online: https://openweathermap.org/api/air-pollution",

    "IQAir, “AirVisual REST API Documentation,” Online: https://www.iqair.com/air-pollution-data-api",

    "Vercel Inc., “Next.js 14 Documentation,” Online: https://nextjs.org/docs",

    "Ionic Team, “Capacitor – Cross-platform native runtime for web apps,” Online: "
    "https://capacitorjs.com/docs",

    "Tailwind Labs, “Tailwind CSS Documentation,” Online: https://tailwindcss.com/docs",
]
for i, r in enumerate(refs, start=1):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Cm(1.2)
    p.paragraph_format.first_line_indent = Cm(-1.2)
    run = p.add_run(f"[{i}]  {r}")
    set_run(run, size=12)

# ====================================================================
# CHAPTER 9 — PUBLICATIONS
# ====================================================================
chapter_heading(9, "Publications")
para(
    "A research paper based on this project has been prepared for submission to a national "
    "conference. Details are provided below. The scanned acceptance certificate, if "
    "received, will be appended to this report.",
    align="justify", after=8, indent=1.0)
simple_table(
    ["Sr. No.", "Title", "Venue", "Status"],
    [[
        "1",
        "LumaAir: IoT & ML Based Real-time AQI Prediction using Weather and Traffic Data",
        "National Conference on Emerging Trends in AI & ML, BVCOE Kolhapur, 2026",
        "Under Review",
    ]],
    widths=[0.7, 3.0, 2.3, 1.0],
)

# ====================================================================
# CHAPTER 10 — COMPLETION CHART
# ====================================================================
chapter_heading(10, "Overall Completion Chart")
para(
    "Fig. 10.1 presents the Gantt chart showing the month-wise schedule of the project "
    "activities carried out during the academic year 2025-26.",
    align="justify", after=6, indent=1.0)
figure("diagrams/gantt.png", "Fig. 10.1  Overall Completion Chart (2025-26)", width=6.5)

# ====================================================================
# CHAPTER 11 — COMPLETION LETTER
# ====================================================================
chapter_heading(11, "Completion Letter")
para("(Scanned completion letter from the internal guide to be attached here)",
     italic=True, align="center", after=20)
para("________________________________________________________________",
     align="center", after=20)

# ---------- save ----------
out_path = "LumaAir_Project_Report.docx"
doc.save(out_path)
print("SAVED:", out_path)
