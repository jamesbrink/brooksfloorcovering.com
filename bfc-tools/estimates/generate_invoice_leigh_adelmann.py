from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
from reportlab.platypus import Image as RLImage
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

OUTPUT = "/mnt/user-data/outputs/BFC Invoice Leigh Adelmann MCSO 1840 S Lewis Mesa AZ.pdf"

DARK_BLUE   = colors.HexColor("#1A3A5C")
MID_BLUE    = colors.HexColor("#2E6DA4")
LIGHT_BLUE  = colors.HexColor("#EAF2FB")
ACCENT_GOLD = colors.HexColor("#C8922A")
LIGHT_GRAY  = colors.HexColor("#F5F5F5")
MID_GRAY    = colors.HexColor("#CCCCCC")
TEXT_DARK   = colors.HexColor("#1C1C1C")
GREEN       = colors.HexColor("#1A7A3C")
RED         = colors.HexColor("#A00000")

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
gold_data = [[Paragraph("Invoice", gold_l), Paragraph("Date: December 7, 2026", gold_r)]]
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
    [Paragraph("Company", lbl_top), Paragraph("Contact", lbl_top), Paragraph("Phone", lbl_top)],
    [Paragraph("Copper State Interiors", val_top_bold),
     Paragraph("Leigh Adelmann", val_top),
     Paragraph("602-757-0469", val_top)],
], colWidths=[2.4*inch, 2.4*inch, 2.4*inch])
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

# Email row
email_table = Table([
    [Paragraph("Email", lbl_top)],
    [Paragraph("leighadelmann@aol.com", val_top)],
], colWidths=[W])
email_table.setStyle(TableStyle([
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
story.append(email_table)

# Job name / address
job_table = Table([
    [Paragraph("Job Name", lbl_top), Paragraph("Job Address", lbl_top)],
    [Paragraph("MCSO", val_top_bold), Paragraph("1840 S Lewis, Mesa AZ 85210", val_top)],
], colWidths=[2.4*inch, 4.8*inch])
job_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), LIGHT_GRAY),
    ("TOPPADDING",    (0,0),(-1,0),  4),
    ("BOTTOMPADDING", (0,0),(-1,0),  1),
    ("TOPPADDING",    (0,1),(-1,1),  2),
    ("BOTTOMPADDING", (0,1),(-1,1),  6),
    ("LEFTPADDING",   (0,0),(-1,-1), 10),
    ("RIGHTPADDING",  (0,0),(-1,-1), 6),
    ("LINEAFTER",     (0,0),(0,-1),  0.5, MID_GRAY),
    ("LINEBELOW",     (0,1),(-1,1),  1, MID_GRAY),
    ("VALIGN",        (0,0),(-1,-1), "TOP"),
]))
story.append(job_table)
story.append(Spacer(1, 10))

# ── COLUMN STYLES ─────────────────────────────────────────────
ch   = ParagraphStyle("CH",  parent=styles["Normal"], fontSize=8,
    fontName="Helvetica-Bold", textColor=colors.HexColor("#555555"))
ch_c = ParagraphStyle("CHC", parent=styles["Normal"], fontSize=8,
    fontName="Helvetica-Bold", textColor=colors.HexColor("#555555"), alignment=TA_CENTER)
ch_r = ParagraphStyle("CHR", parent=styles["Normal"], fontSize=8,
    fontName="Helvetica-Bold", textColor=colors.HexColor("#555555"), alignment=TA_RIGHT)
desc_s   = ParagraphStyle("DS",  parent=styles["Normal"], fontSize=10,
    fontName="Helvetica", textColor=TEXT_DARK, leading=14)
detail_s = ParagraphStyle("DT",  parent=styles["Normal"], fontSize=8.5,
    fontName="Helvetica-Oblique", textColor=colors.HexColor("#555555"), leading=12)
qty_s    = ParagraphStyle("QS",  parent=styles["Normal"], fontSize=10,
    fontName="Helvetica", textColor=TEXT_DARK, alignment=TA_CENTER, leading=14)
amt_s    = ParagraphStyle("AS",  parent=styles["Normal"], fontSize=10,
    fontName="Helvetica-Bold", textColor=TEXT_DARK, alignment=TA_RIGHT, leading=14)
amt_grn  = ParagraphStyle("AG",  parent=styles["Normal"], fontSize=10,
    fontName="Helvetica-Bold", textColor=GREEN, alignment=TA_RIGHT, leading=14)
amt_red  = ParagraphStyle("AR",  parent=styles["Normal"], fontSize=10,
    fontName="Helvetica-Bold", textColor=RED, alignment=TA_RIGHT, leading=14)

COL_W = [2.8*inch, 1.6*inch, 1.4*inch, 1.4*inch]  # Desc | Qty | Unit Price | Amount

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

def col_header_row():
    t = Table([[
        Paragraph("Description", ch),
        Paragraph("Qty", ch_c),
        Paragraph("Unit Price", ch_r),
        Paragraph("Amount", ch_r),
    ]], colWidths=COL_W)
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

def line_items_table(items):
    # items: list of (desc_paras, qty_str, unit_str, amt_str)
    rows = []
    for desc_paras, qty_str, unit_str, amt_str in items:
        rows.append([
            desc_paras,
            Paragraph(qty_str, qty_s),
            Paragraph(unit_str, amt_s),
            Paragraph(amt_str, amt_s),
        ])
    t = Table(rows, colWidths=COL_W)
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

def summary_row(label, amount, style=None, bg=None):
    if style is None:
        style = amt_s
    if bg is None:
        bg = LIGHT_BLUE
    lbl_style = ParagraphStyle("SRL", parent=styles["Normal"], fontSize=10,
        fontName="Helvetica-Bold", textColor=DARK_BLUE, alignment=TA_RIGHT)
    t = Table([[Paragraph(label, lbl_style), Paragraph(amount, style)]],
              colWidths=[5.8*inch, 1.4*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,-1), bg),
        ("TOPPADDING",    (0,0),(-1,-1), 6),
        ("BOTTOMPADDING", (0,0),(-1,-1), 6),
        ("LEFTPADDING",   (0,0),(-1,-1), 12),
        ("RIGHTPADDING",  (-1,0),(-1,-1), 12),
        ("BOX",           (0,0),(-1,-1), 0.5, MID_GRAY),
    ]))
    return t

# ── KEY AMOUNTS ───────────────────────────────────────────────
contract_total  = 20500.00
payment_made    = 10000.00
balance_due     = contract_total - payment_made   # 10,500.00

# ══════════════════════════════════════════════════════════════
# SECTION: POLISHABLE OVERLAY
# ══════════════════════════════════════════════════════════════
items = [
    ([
        Paragraph("Profile Ardex Topping", desc_s),
        Paragraph("Grind — 70 grit 10 seg metal, 120 grit 10 seg metal, or 50 grit hybrid ceramic", detail_s),
        Paragraph("Edging to match — finish locations per print", detail_s),
     ],
     "8,200 sqft", "$2.50/sqft", f"${contract_total:,.2f}"),
]

story.append(KeepTogether([
    section_header("Polishable Overlay — MCSO, 1840 S Lewis Mesa AZ 85210"),
    col_header_row(),
    line_items_table(items),
]))
story.append(Spacer(1, 2))

# ── TOTALS BLOCK ──────────────────────────────────────────────
story.append(summary_row("Contract Total", f"${contract_total:,.2f}", style=amt_s))
story.append(summary_row("Payment Received", f"-${payment_made:,.2f}", style=amt_red))

# Balance due — prominent
bal_lbl = ParagraphStyle("BDL", parent=styles["Normal"], fontSize=12,
    fontName="Helvetica-Bold", textColor=colors.white, alignment=TA_RIGHT)
bal_amt = ParagraphStyle("BDA", parent=styles["Normal"], fontSize=12,
    fontName="Helvetica-Bold", textColor=colors.white, alignment=TA_RIGHT)
bal_table = Table([[
    Paragraph("BALANCE DUE", bal_lbl),
    Paragraph(f"${balance_due:,.2f}", bal_amt),
]], colWidths=[5.8*inch, 1.4*inch])
bal_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), DARK_BLUE),
    ("TOPPADDING",    (0,0),(-1,-1), 10),
    ("BOTTOMPADDING", (0,0),(-1,-1), 10),
    ("LEFTPADDING",   (0,0),(-1,-1), 12),
    ("RIGHTPADDING",  (-1,0),(-1,-1), 12),
]))
story.append(bal_table)
story.append(Spacer(1, 10))

# ── NOTES ─────────────────────────────────────────────────────
notes_style = ParagraphStyle("NS", parent=styles["Normal"], fontSize=8.5,
    fontName="Helvetica-Oblique", textColor=colors.HexColor("#555555"), leading=12)
notes_table = Table([[Paragraph(
    "Notes: Measurements per Leigh. Price includes normal prep. Any additional prep will be judged "
    "at time of install and billed accordingly at that time.",
    notes_style)]], colWidths=[W])
notes_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), LIGHT_GRAY),
    ("TOPPADDING",    (0,0),(-1,-1), 6),
    ("BOTTOMPADDING", (0,0),(-1,-1), 6),
    ("LEFTPADDING",   (0,0),(-1,-1), 10),
    ("BOX",           (0,0),(-1,-1), 0.5, MID_GRAY),
]))
story.append(notes_table)
story.append(Spacer(1, 6))

# ── TERMS ─────────────────────────────────────────────────────
terms_style = ParagraphStyle("TS", parent=styles["Normal"], fontSize=8,
    fontName="Helvetica-Oblique", textColor=colors.HexColor("#555555"),
    alignment=TA_CENTER, leading=12)
terms_table = Table([[Paragraph(
    "Terms: Deposit Required  |  Balance Due  |  Pricing valid for 30 days from date of invoice.",
    terms_style)]], colWidths=[W])
terms_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), LIGHT_GRAY),
    ("TOPPADDING",    (0,0),(-1,-1), 6),
    ("BOTTOMPADDING", (0,0),(-1,-1), 6),
    ("BOX",           (0,0),(-1,-1), 0.5, MID_GRAY),
]))
story.append(terms_table)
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
