"""Shared general-info block for BFC estimates (A.R.S. 32-1158(A) items 2 and 5).

Covers: customer, phone, email, contact, customer/owner mailing address,
job name/number (optional) and job address.

Usage in an estimate script:
    from bfc_job_info import job_info_block, SAME_AS_JOB
    story.extend(job_info_block(
        W,
        customer="Mary Feininger",
        phone="616-690-2910",
        email="mjfeininger@yahoo.com",
        job_address="20285 E. Maya Rd, Queen Creek, AZ 85142",
        contact=None,                    # contact person, if different from customer
        customer_address=SAME_AS_JOB,    # residential: owner lives at job address
        #   commercial/contractor: pass the contractor's mailing address if known
        #   None leaves a blank line to fill in by hand
        job_name=None,                   # e.g. "JLL - CyrusOne | Job #26839-2"
    ))
"""
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

DARK_BLUE = colors.HexColor("#1A3A5C")
LIGHT_GRAY = colors.HexColor("#F5F5F5")
MID_GRAY = colors.HexColor("#CCCCCC")
TEXT_DARK = colors.HexColor("#1C1C1C")

SAME_AS_JOB = "__SAME_AS_JOB__"
BLANK_LINE = "_" * 60


def _styles():
    s = getSampleStyleSheet()
    lbl = ParagraphStyle("JILBL", parent=s["Normal"], fontSize=7,
        fontName="Helvetica-Bold", textColor=colors.HexColor("#888888"), leading=9)
    val = ParagraphStyle("JIVAL", parent=s["Normal"], fontSize=9,
        fontName="Helvetica", textColor=TEXT_DARK, leading=13)
    bold = ParagraphStyle("JIBOLD", parent=s["Normal"], fontSize=9,
        fontName="Helvetica-Bold", textColor=DARK_BLUE, leading=13)
    return lbl, val, bold


def _row(cols, widths, rows, line_below=1.0, line_color=MID_GRAY, first=False):
    t = Table(rows, colWidths=widths)
    style = [
        ("BACKGROUND",    (0,0),(-1,-1), LIGHT_GRAY),
        ("TOPPADDING",    (0,0),(-1,0),  5 if first else 4),
        ("BOTTOMPADDING", (0,0),(-1,0),  1),
        ("TOPPADDING",    (0,1),(-1,1),  2),
        ("BOTTOMPADDING", (0,1),(-1,1),  6),
        ("LEFTPADDING",   (0,0),(-1,-1), 10),
        ("RIGHTPADDING",  (0,0),(-1,-1), 6),
        ("LINEBELOW",     (0,1),(-1,1),  line_below, line_color),
        ("VALIGN",        (0,0),(-1,-1), "TOP"),
    ]
    if len(widths) > 1:
        style.append(("LINEAFTER", (0,0),(len(widths)-2,-1), 0.5, MID_GRAY))
    t.setStyle(TableStyle(style))
    return t


def job_info_block(W, customer, phone, email, job_address,
                   contact=None, customer_address=None, job_name=None):
    lbl, val, bold = _styles()
    flow = []

    # Customer / Phone / Email
    flow.append(_row(3, [2.4*inch, 1.8*inch, W - 4.2*inch], [
        [Paragraph("Customer", lbl), Paragraph("Phone", lbl), Paragraph("Email", lbl)],
        [Paragraph(customer, bold), Paragraph(phone, val), Paragraph(email, val)],
    ], line_below=1.5, line_color=DARK_BLUE, first=True))

    # Customer / owner mailing address (A.R.S. 32-1158(A)(2)), beside the contact
    # person when there is one
    if customer_address == SAME_AS_JOB:
        addr_txt = "Same as job address"
    elif customer_address:
        addr_txt = customer_address
    else:
        addr_txt = BLANK_LINE
    if contact:
        flow.append(_row(2, [W * 0.4, W * 0.6], [
            [Paragraph("Contact", lbl), Paragraph("Customer / Owner Mailing Address", lbl)],
            [Paragraph(contact, val), Paragraph(addr_txt, val)],
        ]))
    else:
        flow.append(_row(1, [W], [
            [Paragraph("Customer / Owner Mailing Address", lbl)],
            [Paragraph(addr_txt, val)],
        ]))

    # Job name / number (optional) and job address
    if job_name:
        flow.append(_row(2, [W * 0.4, W * 0.6], [
            [Paragraph("Job Name / Number", lbl), Paragraph("Job Address", lbl)],
            [Paragraph(job_name, val), Paragraph(job_address, val)],
        ]))
    else:
        flow.append(_row(1, [W], [
            [Paragraph("Job Address", lbl)],
            [Paragraph(job_address, val)],
        ]))
    return flow
