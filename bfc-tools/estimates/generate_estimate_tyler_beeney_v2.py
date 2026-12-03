from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
from reportlab.platypus import Image as RLImage
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

OUTPUT = "/mnt/user-data/outputs/BFC Estimate Tyler Beeney 15041 S 39th Pl Phoenix v2.pdf"

DARK_BLUE   = colors.HexColor("#1A3A5C")
MID_BLUE    = colors.HexColor("#2E6DA4")
LIGHT_BLUE  = colors.HexColor("#EAF2FB")
ACCENT_GOLD = colors.HexColor("#C8922A")
LIGHT_GRAY  = colors.HexColor("#F5F5F5")
MID_GRAY    = colors.HexColor("#CCCCCC")
TEXT_DARK   = colors.HexColor("#1C1C1C")
GREEN       = colors.HexColor("#1A7A3C")

doc = SimpleDocTemplate(
    OUTPUT, pagesize=letter,
    leftMargin=0.65*inch, rightMargin=0.65*inch,
    topMargin=0.45*inch, bottomMargin=0.45*inch,
)

styles = getSampleStyleSheet()
story = []
W = 7.2*inch

# ── LOGO HEADER ───────────────────────────────────────────────
logo = RLImage("/home/claude/bfc_logo_final.jpg", width=2.5*inch, height=0.55*inch)
contact_style = ParagraphStyle("CS", parent=styles["Normal"],
    fontSize=8, fontName="Helvetica", textColor=colors.HexColor("#444444"),
    alignment=TA_RIGHT, leading=12)
contact_info = (
    "4410 W. Union Hills Dr. Ste 7-125, Glendale AZ 85308<br/>"
    "P: 623-688-8422  |  Services@BrooksFloorCovering.com  |  ROC #226840"
)
header_table = Table([[logo, Paragraph(contact_info, contact_style)]],
                     colWidths=[2.8*inch, 4.4*inch])
header_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), colors.white),
    ("VALIGN",        (0,0),(-1,-1), "MIDDLE"),
    ("TOPPADDING",    (0,0),(-1,-1), 6),
    ("BOTTOMPADDING", (0,0),(-1,-1), 6),
    ("LEFTPADDING",   (0,0),(0,-1),  0),
    ("RIGHTPADDING",  (1,0),(1,-1),  0),
    ("LINEBELOW",     (0,0),(-1,-1), 2, DARK_BLUE),
]))
story.append(header_table)
story.append(Spacer(1, 5))

# ── GOLD SUBHEADER ────────────────────────────────────────────
gold_l = ParagraphStyle("GL", parent=styles["Normal"], fontSize=10,
    fontName="Helvetica-Bold", textColor=colors.white, alignment=TA_LEFT)
gold_r = ParagraphStyle("GR", parent=styles["Normal"], fontSize=10,
    fontName="Helvetica-Bold", textColor=colors.white, alignment=TA_RIGHT)
gold_data = [[Paragraph("Estimate", gold_l), Paragraph("Date: December 2, 2026", gold_r)]]
gold_table = Table(gold_data, colWidths=[3.6*inch, 3.6*inch])
gold_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), ACCENT_GOLD),
    ("TOPPADDING",    (0,0),(-1,-1), 6),
    ("BOTTOMPADDING", (0,0),(-1,-1), 6),
    ("LEFTPADDING",   (0,0),(0,-1),  12),
    ("RIGHTPADDING",  (1,0),(1,-1),  12),
]))
story.append(gold_table)

# ── CUSTOMER INFO ─────────────────────────────────────────────
lbl_top      = ParagraphStyle("LTOP",  parent=styles["Normal"], fontSize=7,
    fontName="Helvetica-Bold", textColor=colors.HexColor("#888888"), leading=9)
val_top      = ParagraphStyle("VTOP",  parent=styles["Normal"], fontSize=9,
    fontName="Helvetica", textColor=TEXT_DARK, leading=13)
val_top_bold = ParagraphStyle("VTOPB", parent=styles["Normal"], fontSize=9,
    fontName="Helvetica-Bold", textColor=DARK_BLUE, leading=13)

cust_table = Table([
    [Paragraph("Customer", lbl_top), Paragraph("Phone", lbl_top), Paragraph("Email", lbl_top)],
    [Paragraph("Tyler Beeney", val_top_bold),
     Paragraph("301-904-1009", val_top),
     Paragraph("tybeeney@gmail.com", val_top)],
], colWidths=[2.4*inch, 1.8*inch, 3.0*inch])
cust_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), LIGHT_GRAY),
    ("TOPPADDING",    (0,0),(-1,0),  5),
    ("BOTTOMPADDING", (0,0),(-1,0),  1),
    ("TOPPADDING",    (0,1),(-1,1),  2),
    ("BOTTOMPADDING", (0,1),(-1,1),  6),
    ("LEFTPADDING",   (0,0),(-1,-1), 10),
    ("RIGHTPADDING",  (0,0),(-1,-1), 6),
    ("LINEAFTER",     (0,0),(1,-1),  0.5, MID_GRAY),
    ("LINEBELOW",     (0,1),(-1,1),  1.5, DARK_BLUE),
    ("VALIGN",        (0,0),(-1,-1), "TOP"),
]))
story.append(cust_table)

# Job address row
addr_table = Table([
    [Paragraph("Job Address", lbl_top)],
    [Paragraph("15041 S 39th Pl, Phoenix, AZ 85044", val_top)],
], colWidths=[W])
addr_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), LIGHT_GRAY),
    ("TOPPADDING",    (0,0),(-1,0),  4),
    ("BOTTOMPADDING", (0,0),(-1,0),  1),
    ("TOPPADDING",    (0,1),(-1,1),  2),
    ("BOTTOMPADDING", (0,1),(-1,1),  6),
    ("LEFTPADDING",   (0,0),(-1,-1), 10),
    ("RIGHTPADDING",  (0,0),(-1,-1), 6),
    ("LINEBELOW",     (0,1),(-1,1),  1, MID_GRAY),
    ("VALIGN",        (0,0),(-1,-1), "TOP"),
]))
story.append(addr_table)

# Scope of work row
scope_table = Table([
    [Paragraph("Scope of Work", lbl_top)],
    [Paragraph("Guest Bathroom — Shower, Tub Surround, Wainscot", val_top)],
], colWidths=[W])
scope_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), LIGHT_GRAY),
    ("TOPPADDING",    (0,0),(-1,0),  4),
    ("BOTTOMPADDING", (0,0),(-1,0),  1),
    ("TOPPADDING",    (0,1),(-1,1),  2),
    ("BOTTOMPADDING", (0,1),(-1,1),  6),
    ("LEFTPADDING",   (0,0),(-1,-1), 10),
    ("RIGHTPADDING",  (0,0),(-1,-1), 6),
    ("LINEBELOW",     (0,1),(-1,1),  1, MID_GRAY),
    ("VALIGN",        (0,0),(-1,-1), "TOP"),
]))
story.append(scope_table)
story.append(Spacer(1, 10))

# ── STYLES ────────────────────────────────────────────────────
ch   = ParagraphStyle("CH",  parent=styles["Normal"], fontSize=8,
    fontName="Helvetica-Bold", textColor=colors.HexColor("#555555"))
ch_r = ParagraphStyle("CHR", parent=styles["Normal"], fontSize=8,
    fontName="Helvetica-Bold", textColor=colors.HexColor("#555555"), alignment=TA_RIGHT)
desc_s   = ParagraphStyle("DS",  parent=styles["Normal"], fontSize=10,
    fontName="Helvetica", textColor=TEXT_DARK, leading=14)
detail_s = ParagraphStyle("DT",  parent=styles["Normal"], fontSize=8.5,
    fontName="Helvetica-Oblique", textColor=colors.HexColor("#555555"), leading=12)
amt_s    = ParagraphStyle("AS",  parent=styles["Normal"], fontSize=10,
    fontName="Helvetica-Bold", textColor=TEXT_DARK, alignment=TA_RIGHT, leading=14)
amt_grn  = ParagraphStyle("AG",  parent=styles["Normal"], fontSize=10,
    fontName="Helvetica-Bold", textColor=GREEN, alignment=TA_RIGHT, leading=14)

COL_W2 = [5.4*inch, 1.8*inch]

def section_header(text):
    t = Table([[Paragraph(text, ParagraphStyle("SH", parent=styles["Normal"],
        fontSize=11, fontName="Helvetica-Bold", textColor=colors.white))]], colWidths=[W])
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,-1), MID_BLUE),
        ("TOPPADDING",    (0,0),(-1,-1), 7),
        ("BOTTOMPADDING", (0,0),(-1,-1), 7),
        ("LEFTPADDING",   (0,0),(-1,-1), 12),
    ]))
    return t

def col_header_row2():
    t = Table([[Paragraph("Description", ch), Paragraph("Amount", ch_r)]], colWidths=COL_W2)
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,-1), LIGHT_GRAY),
        ("TOPPADDING",    (0,0),(-1,-1), 5),
        ("BOTTOMPADDING", (0,0),(-1,-1), 5),
        ("LEFTPADDING",   (0,0),(-1,-1), 12),
        ("RIGHTPADDING",  (-1,0),(-1,-1), 12),
        ("LINEBELOW",     (0,0),(-1,-1), 0.5, MID_GRAY),
        ("BOX",           (0,0),(-1,-1), 0.5, MID_GRAY),
    ]))
    return t

def line_items_table2(items):
    rows = []
    for desc_paras, amt_str in items:
        rows.append([desc_paras, Paragraph(amt_str, amt_s)])
    t = Table(rows, colWidths=COL_W2)
    t.setStyle(TableStyle([
        ("TOPPADDING",    (0,0),(-1,-1), 8),
        ("BOTTOMPADDING", (0,0),(-1,-1), 8),
        ("LEFTPADDING",   (0,0),(-1,-1), 12),
        ("RIGHTPADDING",  (-1,0),(-1,-1), 12),
        ("VALIGN",        (0,0),(-1,-1), "TOP"),
        ("BOX",           (0,0),(-1,-1), 0.5, MID_GRAY),
        ("LINEBELOW",     (0,0),(-1,-2), 0.5, MID_GRAY),
        ("BACKGROUND",    (0,0),(-1,-1), LIGHT_BLUE),
    ]))
    return t

def total_row2(label, amount):
    t = Table([[
        Paragraph(label, ParagraphStyle("TL3", parent=styles["Normal"], fontSize=10,
            fontName="Helvetica-Bold", textColor=DARK_BLUE, alignment=TA_RIGHT)),
        Paragraph(amount, amt_grn),
    ]], colWidths=COL_W2)
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,-1), LIGHT_BLUE),
        ("TOPPADDING",    (0,0),(-1,-1), 7),
        ("BOTTOMPADDING", (0,0),(-1,-1), 7),
        ("LEFTPADDING",   (0,0),(-1,-1), 12),
        ("RIGHTPADDING",  (-1,0),(-1,-1), 12),
        ("LINEABOVE",     (0,0),(-1,0),  1.5, MID_BLUE),
        ("BOX",           (0,0),(-1,-1), 0.5, MID_GRAY),
    ]))
    return t

# ══════════════════════════════════════════════════════════════
# SECTION 1: TILE INSTALL — LABOR ONLY
# ══════════════════════════════════════════════════════════════
labor_total = 2500.00

labor_items = [
    ([Paragraph("Install owner supplied Schluter Kerdi waterproofing membrane in shower — customer supplied Curdy all-set thinset", desc_s)],
     ""),
    ([Paragraph("Install owner supplied terrazzo look porcelain 8x8 tile — shower surround from tub to ceiling, in straight lay pattern", desc_s)],
     ""),
    ([Paragraph("Install owner supplied terrazzo look porcelain 8x8 tile — 4-foot wainscot around bathroom walls, in straight lay pattern", desc_s)],
     ""),
    ([Paragraph("Labor only — customer furnishing all materials including tile, thinset, grout, and Kerdi waterproofing", detail_s)],
     f"${labor_total:,.2f}"),
]

story.append(KeepTogether([
    section_header("Tile Install — Guest Bathroom"),
    col_header_row2(),
    line_items_table2(labor_items),
    total_row2("Total", f"${labor_total:,.2f}"),
]))
story.append(Spacer(1, 12))

# ══════════════════════════════════════════════════════════════
# GRAND TOTAL
# ══════════════════════════════════════════════════════════════
grand_total = labor_total

grand_style_l = ParagraphStyle("GTL", parent=styles["Normal"], fontSize=12,
    fontName="Helvetica-Bold", textColor=colors.white, alignment=TA_RIGHT)
grand_style_r = ParagraphStyle("GTR", parent=styles["Normal"], fontSize=12,
    fontName="Helvetica-Bold", textColor=colors.white, alignment=TA_RIGHT)
grand_table = Table([[
    Paragraph("GRAND TOTAL", grand_style_l),
    Paragraph(f"${grand_total:,.2f}", grand_style_r),
]], colWidths=COL_W2)
grand_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), DARK_BLUE),
    ("TOPPADDING",    (0,0),(-1,-1), 10),
    ("BOTTOMPADDING", (0,0),(-1,-1), 10),
    ("LEFTPADDING",   (0,0),(-1,-1), 12),
    ("RIGHTPADDING",  (-1,0),(-1,-1), 12),
]))
story.append(grand_table)
story.append(Spacer(1, 10))

# ══════════════════════════════════════════════════════════════
# TERMS / NOTES
# ══════════════════════════════════════════════════════════════
terms_style = ParagraphStyle("TS", parent=styles["Normal"], fontSize=8,
    fontName="Helvetica-Oblique", textColor=colors.HexColor("#555555"),
    alignment=TA_CENTER, leading=12)
terms_table = Table([[Paragraph(
    "Terms: Deposit Required  |  Balance due upon completion  |  Pricing valid for 30 days  |  "
    "Labor only — does not include materials  |  "
    "Does not include anti-fracture membrane, leveling, or excessive thinset  |  "
    "Does not include unforeseen conditions",
    terms_style)]], colWidths=[W])
terms_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), LIGHT_GRAY),
    ("TOPPADDING",    (0,0),(-1,-1), 6),
    ("BOTTOMPADDING", (0,0),(-1,-1), 6),
    ("BOX",           (0,0),(-1,-1), 0.5, MID_GRAY),
]))
story.append(terms_table)
story.append(Spacer(1, 10))

# ── CUSTOMER SIGNATURE ────────────────────────────────────────
sig_lbl = ParagraphStyle("SL", parent=styles["Normal"], fontSize=9,
    fontName="Helvetica-Bold", textColor=DARK_BLUE)
sig_table = Table([[Paragraph("Customer Signature:", sig_lbl), ""]], colWidths=[2.5*inch, W - 2.5*inch])
sig_table.setStyle(TableStyle([
    ("BOX",           (0,0),(-1,-1), 0.75, DARK_BLUE),
    ("BACKGROUND",    (0,0),(-1,-1), colors.white),
    ("TOPPADDING",    (0,0),(-1,-1), 14),
    ("BOTTOMPADDING", (0,0),(-1,-1), 14),
    ("LEFTPADDING",   (0,0),(-1,-1), 10),
    ("LINEAFTER",     (0,0),(0,0),   0.5, MID_GRAY),
    ("VALIGN",        (0,0),(-1,-1), "MIDDLE"),
]))
story.append(sig_table)
story.append(Spacer(1, 14))

# ── FOOTER ────────────────────────────────────────────────────
story.append(HRFlowable(width="100%", thickness=1, color=MID_GRAY))
story.append(Spacer(1, 6))
story.append(Paragraph(
    "Brooks Floor Covering  |  brooksfloorcovering.com  |  ROC #226840  |  Services@BrooksFloorCovering.com",
    ParagraphStyle("Ft", parent=styles["Normal"], fontSize=8,
        fontName="Helvetica", textColor=colors.HexColor("#999999"), alignment=TA_CENTER)))

doc.build(story)
print(f"Done → {OUTPUT}")

# ── APPEND T&C ────────────────────────────────────────────────
from pypdf import PdfReader, PdfWriter

TC_PATH = "/mnt/user-data/outputs/BFC_Terms_and_Conditions_Updated.pdf"
writer = PdfWriter()
for page in PdfReader(OUTPUT).pages:
    writer.add_page(page)
for page in PdfReader(TC_PATH).pages:
    writer.add_page(page)
with open(OUTPUT, "wb") as f:
    writer.write(f)
print("T&C appended.")
