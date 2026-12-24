"""Blank, print-and-handwrite BFC forms: estimate (with T&C attached), invoice, change order.

    python generate_blank_forms.py
"""
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (HRFlowable, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle)
from reportlab.platypus import Image as RLImage

import os
OUT_DIR = "/mnt/user-data/outputs"
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bfc_logo_final.jpg")
TC_PATH = f"{OUT_DIR}/BFC_Terms_and_Conditions_Updated.pdf"

DARK_BLUE = colors.HexColor("#1A3A5C"); MID_BLUE = colors.HexColor("#2E6DA4")
ACCENT_GOLD = colors.HexColor("#C8922A"); LIGHT_GRAY = colors.HexColor("#F5F5F5")
MID_GRAY = colors.HexColor("#999999"); TEXT_DARK = colors.HexColor("#1C1C1C")
W = 7.2 * inch
ss = getSampleStyleSheet()
P = lambda n, **k: ParagraphStyle(n, parent=ss["Normal"], **k)  # noqa: E731
LBL = P("l", fontSize=7.5, fontName="Helvetica-Bold", textColor=colors.HexColor("#666666"), leading=9)
SIG = P("s", fontSize=9.5, fontName="Helvetica-Bold", textColor=DARK_BLUE)
NOTE = P("n", fontSize=8, fontName="Helvetica-Oblique", textColor=colors.HexColor("#555555"), alignment=TA_CENTER, leading=11)
CH = P("ch", fontSize=8.5, fontName="Helvetica-Bold", textColor=colors.white)
CHR = P("chr", fontSize=8.5, fontName="Helvetica-Bold", textColor=colors.white, alignment=TA_RIGHT)
TOT = P("t", fontSize=10, fontName="Helvetica-Bold", textColor=DARK_BLUE, alignment=TA_RIGHT)


def header(title, date_label="Date:"):
    logo = RLImage(LOGO, width=2.5 * inch, height=0.55 * inch)
    info = P("i", fontSize=8, fontName="Helvetica", textColor=colors.HexColor("#444444"), alignment=TA_RIGHT, leading=12)
    h = Table([[logo, Paragraph("4410 W. Union Hills Dr. Ste 7-125, Glendale AZ 85308<br/>"
                                "P: 623-688-8422  |  Services@BrooksFloorCovering.com  |  ROC #226840", info)]],
              colWidths=[2.8 * inch, 4.4 * inch])
    h.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (0, -1), 0),
                           ("RIGHTPADDING", (1, 0), (1, -1), 0), ("LINEBELOW", (0, 0), (-1, -1), 2, DARK_BLUE),
                           ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    gl = P("gl", fontSize=11, fontName="Helvetica-Bold", textColor=colors.white)
    gr = P("gr", fontSize=10, fontName="Helvetica-Bold", textColor=colors.white, alignment=TA_RIGHT)
    g = Table([[Paragraph(title, gl), Paragraph(f"{date_label}  ______ / ______ / ________", gr)]],
              colWidths=[3.2 * inch, 4.0 * inch])
    g.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), ACCENT_GOLD), ("TOPPADDING", (0, 0), (-1, -1), 6),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 6), ("LEFTPADDING", (0, 0), (0, -1), 12),
                           ("RIGHTPADDING", (1, 0), (1, -1), 12)]))
    return [h, Spacer(1, 4), g, Spacer(1, 6)]


def fields(row_labels, widths, height=0.32 * inch):
    """One row of blank write-in boxes: label on top, empty space below."""
    cells = [[Paragraph(l, LBL) for l in row_labels], [""] * len(row_labels)]
    t = Table(cells, colWidths=[W * w for w in widths], rowHeights=[None, height])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.75, MID_GRAY), ("INNERGRID", (0, 0), (-1, -1), 0.5, MID_GRAY),
                           ("LINEBELOW", (0, 0), (-1, 0), 0, colors.white),
                           ("TOPPADDING", (0, 0), (-1, 0), 3), ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
                           ("LEFTPADDING", (0, 0), (-1, -1), 6)]))
    return t


def lines_table(heads, widths, n_rows, row_h=0.33 * inch):
    rows = [[Paragraph(h, CHR if i else CH) for i, h in enumerate(heads)]] + [[""] * len(heads)] * n_rows
    t = Table(rows, colWidths=[W * w for w in widths], rowHeights=[0.26 * inch] + [row_h] * n_rows)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), MID_BLUE), ("GRID", (0, 0), (-1, -1), 0.5, MID_GRAY),
                           ("VALIGN", (0, 0), (-1, 0), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 6),
                           ("RIGHTPADDING", (-1, 0), (-1, -1), 6)]))
    return t


def total_rows(labels, label_w=0.55):
    rows = [[Paragraph(l, TOT), ""] for l in labels]
    t = Table(rows, colWidths=[W * (1 - 0.25), W * 0.25], rowHeights=[0.27 * inch] * len(labels))
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.75, MID_GRAY), ("INNERGRID", (0, 0), (-1, -1), 0.5, MID_GRAY),
                           ("BACKGROUND", (0, 0), (0, -1), LIGHT_GRAY), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("RIGHTPADDING", (0, 0), (0, -1), 8)]))
    return t


def note_box(text):
    t = Table([[Paragraph(text, NOTE)]], colWidths=[W])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LIGHT_GRAY), ("BOX", (0, 0), (-1, -1), 0.5, MID_GRAY),
                           ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t


def signatures(customer_label="Customer Signature:", row_h=0.42 * inch):
    t = Table([[Paragraph(customer_label, SIG), "", Paragraph("Date:", SIG), ""],
               [Paragraph("Brooks Floor Covering:", SIG), "", Paragraph("Date:", SIG), ""]],
              colWidths=[1.8 * inch, 3.2 * inch, 0.6 * inch, W - 5.6 * inch], rowHeights=[row_h, row_h])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.75, DARK_BLUE), ("LINEBELOW", (0, 0), (-1, 0), 0.5, MID_GRAY),
                           ("LINEAFTER", (0, 0), (2, -1), 0.5, MID_GRAY), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8)]))
    return t


FOOT = Paragraph("Brooks Floor Covering  |  brooksfloorcovering.com  |  ROC #226840  |  Services@BrooksFloorCovering.com",
                 P("f", fontSize=8, fontName="Helvetica", textColor=colors.HexColor("#999999"), alignment=TA_CENTER))


def build(path, story):
    SimpleDocTemplate(path, pagesize=letter, leftMargin=0.65 * inch, rightMargin=0.65 * inch,
                      topMargin=0.4 * inch, bottomMargin=0.4 * inch).build(story)


def gap(h=6):
    return Spacer(1, h)


def estimate(path):
    s = header("Estimate")
    s += [fields(["Customer", "Phone", "Email"], [0.38, 0.27, 0.35]), gap(3),
          fields(["Contact (if different)", "Customer / Owner Mailing Address"], [0.38, 0.62]), gap(3),
          fields(["Job Name / Number", "Job Address"], [0.38, 0.62]), gap(3),
          fields(["Scope of Work"], [1], height=0.42 * inch), gap(5),
          lines_table(["Description", "Qty", "Price", "Amount"], [0.55, 0.12, 0.15, 0.18], 11, 0.3 * inch), gap(3),
          total_rows(["Tax", "TOTAL"]), gap(5),
          note_box("Terms: Deposit Required  |  Balance due upon completion  |  Pricing valid for 30 days"),
          gap(5),
          fields(["Deposit Due at Signing", "Estimated Start Date", "Estimated Job Duration"], [1 / 3, 1 / 3, 1 / 3], 0.3 * inch),
          fields(["Progress Payments / Stages (if any)"], [1], 0.3 * inch), gap(5),
          signatures(row_h=0.36 * inch), gap(4), HRFlowable(width="100%", thickness=1, color=colors.HexColor("#CCCCCC")), gap(4), FOOT]
    build(path, s)
    from pypdf import PdfReader, PdfWriter
    w = PdfWriter()
    for p in list(PdfReader(path).pages) + list(PdfReader(TC_PATH).pages):
        w.add_page(p)
    with open(path, "wb") as f:
        w.write(f)


def invoice(path):
    s = header("Invoice")
    s += [fields(["Customer", "Phone", "Email"], [0.38, 0.27, 0.35]), gap(3),
          fields(["Customer / Owner Mailing Address", "Invoice #"], [0.7, 0.3]), gap(3),
          fields(["Job Name / Number", "Job Address"], [0.38, 0.62]), gap(3),
          fields(["Scope of Work"], [1], height=0.5 * inch), gap(6),
          lines_table(["Description", "Qty", "Price", "Amount"], [0.55, 0.12, 0.15, 0.18], 13, 0.3 * inch), gap(3),
          total_rows(["Subtotal", "Tax", "TOTAL", "Deposit / Payments Received  ( - )", "BALANCE DUE"]), gap(6),
          note_box("Terms: Balance Due"), gap(8), HRFlowable(width="100%", thickness=1, color=colors.HexColor("#CCCCCC")),
          gap(4), FOOT]
    build(path, s)


def change_order(path):
    s = header("Change Order")
    s += [fields(["Customer", "Phone", "Email"], [0.38, 0.27, 0.35]), gap(3),
          fields(["Job Name / Number", "Job Address"], [0.38, 0.62]), gap(3),
          fields(["Original Estimate / Contract Date", "Change Order #"], [0.6, 0.4]), gap(6),
          lines_table(["Description of Change", "Amount"], [0.78, 0.22], 13), gap(3),
          total_rows(["Total Change Order (add / deduct)"]), gap(6),
          note_box("All other terms of the original agreement remain in effect. Work described above begins only after "
                   "this change order is signed."),
          gap(8), signatures(), gap(8), HRFlowable(width="100%", thickness=1, color=colors.HexColor("#CCCCCC")),
          gap(4), FOOT]
    build(path, s)


if __name__ == "__main__":
    estimate(f"{OUT_DIR}/BFC Blank Estimate Form.pdf")
    invoice(f"{OUT_DIR}/BFC Blank Invoice Form.pdf")
    change_order(f"{OUT_DIR}/BFC Blank Change Order Form.pdf")
    print("done")
