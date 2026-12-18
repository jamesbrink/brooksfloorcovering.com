"""Shared contract sign-off block for BFC estimates (A.R.S. 32-1158(A) items).

Adds per-job fill-ins (deposit, estimated start date and duration, progress payments) and
signature lines for BOTH the customer and Brooks Floor Covering.

Usage in an estimate script:
    from bfc_contract_signoff import contract_signoff
    DEPOSIT_AMOUNT = 1000.00          # dollars, or None to leave a blank line
    EST_START = "January 5, 2027"     # text, or None to leave a blank line
    EST_DURATION = "3 working days"   # text, or None to leave a blank line
    PROGRESS = "None - balance due upon completion"   # or None for a blank line
    story.extend(contract_signoff(W, DEPOSIT_AMOUNT, EST_DURATION, EST_START, PROGRESS))
"""
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import KeepTogether, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

DARK_BLUE = colors.HexColor("#1A3A5C")
LIGHT_GRAY = colors.HexColor("#F5F5F5")
MID_GRAY = colors.HexColor("#CCCCCC")
TEXT_DARK = colors.HexColor("#1C1C1C")


def contract_signoff(W, deposit=None, duration=None, start_date=None, progress=None):
    styles = getSampleStyleSheet()
    lbl = ParagraphStyle("CSL", parent=styles["Normal"], fontSize=7,
        fontName="Helvetica-Bold", textColor=colors.HexColor("#888888"), leading=9)
    val = ParagraphStyle("CSV", parent=styles["Normal"], fontSize=9,
        fontName="Helvetica-Bold", textColor=DARK_BLUE, leading=13)
    sig_lbl = ParagraphStyle("CSG", parent=styles["Normal"], fontSize=9,
        fontName="Helvetica-Bold", textColor=DARK_BLUE)

    dep_txt = f"${deposit:,.2f}" if deposit else "$______________"
    comp_txt = duration if duration else "______________________"
    start_txt = start_date if start_date else "______________________"
    prog_txt = progress if progress else "_" * 70

    flow = []

    third = W / 3
    info = Table([
        [Paragraph("Deposit Due at Signing", lbl), Paragraph("Estimated Start Date", lbl),
         Paragraph("Estimated Job Duration", lbl)],
        [Paragraph(dep_txt, val), Paragraph(start_txt, val), Paragraph(comp_txt, val)],
        [Paragraph("Progress Payments / Stages (if any)", lbl), "", ""],
        [Paragraph(prog_txt, val), "", ""],
    ], colWidths=[third, third, W - 2 * third])
    info.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,-1), LIGHT_GRAY),
        ("SPAN",          (0,2),(-1,2)),
        ("SPAN",          (0,3),(-1,3)),
        ("TOPPADDING",    (0,0),(-1,0),  5),
        ("BOTTOMPADDING", (0,0),(-1,0),  1),
        ("TOPPADDING",    (0,1),(-1,1),  2),
        ("BOTTOMPADDING", (0,1),(-1,1),  6),
        ("TOPPADDING",    (0,2),(-1,2),  4),
        ("BOTTOMPADDING", (0,2),(-1,2),  1),
        ("TOPPADDING",    (0,3),(-1,3),  2),
        ("BOTTOMPADDING", (0,3),(-1,3),  6),
        ("LEFTPADDING",   (0,0),(-1,-1), 10),
        ("LINEAFTER",     (0,0),(1,1),   0.5, MID_GRAY),
        ("LINEBELOW",     (0,1),(-1,1),  0.5, MID_GRAY),
        ("BOX",           (0,0),(-1,-1), 0.5, MID_GRAY),
        ("VALIGN",        (0,0),(-1,-1), "TOP"),
    ]))
    flow += [info, Spacer(1, 5)]

    sig = Table([
        [Paragraph("Customer Signature:", sig_lbl), "", Paragraph("Date:", sig_lbl), ""],
        [Paragraph("Brooks Floor Covering:", sig_lbl), "", Paragraph("Date:", sig_lbl), ""],
    ], colWidths=[1.8*inch, 3.2*inch, 0.6*inch, W - 5.6*inch])
    sig.setStyle(TableStyle([
        ("BOX",           (0,0),(-1,-1), 0.75, DARK_BLUE),
        ("LINEBELOW",     (0,0),(-1,0),  0.5, MID_GRAY),
        ("BACKGROUND",    (0,0),(-1,-1), colors.white),
        ("TOPPADDING",    (0,0),(-1,-1), 9),
        ("BOTTOMPADDING", (0,0),(-1,-1), 9),
        ("LEFTPADDING",   (0,0),(-1,-1), 10),
        ("LINEAFTER",     (0,0),(2,-1),  0.5, MID_GRAY),
        ("VALIGN",        (0,0),(-1,-1), "MIDDLE"),
    ]))
    flow += [sig, Spacer(1, 6)]
    return [KeepTogether(flow)]
