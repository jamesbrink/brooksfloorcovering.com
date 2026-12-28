"""BFC standard estimate template.

One data-driven generator for every estimate (residential, commercial, contractor).
Fill in a JOB dict (see generate_estimate_template.py for a full example) and call
build_estimate(JOB). Anything left out (None / empty) is simply not printed, except the
contract fill-ins (deposit, start date, duration, progress payments, mailing address),
which print as blank lines so they can be written in by hand.

Covers A.R.S. 32-1158(A): contractor name/address/license (header), owner name and mailing
address plus job address, date signed, estimated start/duration, description of work, total
(with tax), deposit, progress payments, Registrar notice (in the T&C) and both signatures.
"""
import os
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (HRFlowable, KeepTogether, Paragraph,
                                SimpleDocTemplate, Spacer, Table, TableStyle)
from reportlab.platypus import Image as RLImage

from bfc_contract_signoff import contract_signoff
from bfc_job_info import SAME_AS_JOB, job_info_block  # noqa: F401  (re-exported)

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bfc_logo_final.jpg")
TC_PATH = "/mnt/user-data/outputs/BFC_Terms_and_Conditions_Updated.pdf"

DARK_BLUE = colors.HexColor("#1A3A5C")
MID_BLUE = colors.HexColor("#2E6DA4")
LIGHT_BLUE = colors.HexColor("#EAF2FB")
ACCENT_GOLD = colors.HexColor("#C8922A")
LIGHT_GRAY = colors.HexColor("#F5F5F5")
MID_GRAY = colors.HexColor("#CCCCCC")
TEXT_DARK = colors.HexColor("#1C1C1C")
GREEN = colors.HexColor("#1A7A3C")
RED = colors.HexColor("#8B0000")

W = 7.2 * inch
COLS4 = [3.6 * inch, 0.9 * inch, 1.0 * inch, 1.7 * inch]   # Description | Qty | Price | Amount
COLS2 = [5.4 * inch, 1.8 * inch]                           # Description | Amount

DEFAULT_TERMS = ("Terms: Deposit Required  |  Balance due upon completion  |  "
                 "Pricing valid for 30 days")


def money(x):
    return f"${x:,.2f}"


def esc(t):
    return escape(str(t))


def _styles():
    s = getSampleStyleSheet()
    P = lambda name, **kw: ParagraphStyle(name, parent=s["Normal"], **kw)  # noqa: E731
    return dict(
        ch=P("ch", fontSize=8, fontName="Helvetica-Bold", textColor=colors.HexColor("#555555")),
        ch_r=P("chr", fontSize=8, fontName="Helvetica-Bold", textColor=colors.HexColor("#555555"), alignment=TA_RIGHT),
        desc=P("desc", fontSize=10, fontName="Helvetica", textColor=TEXT_DARK, leading=14),
        detail=P("detail", fontSize=8.5, fontName="Helvetica-Oblique", textColor=colors.HexColor("#555555"), leading=12),
        red=P("red", fontSize=8.5, fontName="Helvetica-BoldOblique", textColor=RED, leading=12),
        amt=P("amt", fontSize=10, fontName="Helvetica-Bold", textColor=TEXT_DARK, alignment=TA_RIGHT, leading=14),
        qty=P("qty", fontSize=10, fontName="Helvetica", textColor=TEXT_DARK, alignment=TA_RIGHT, leading=14),
        tot_l=P("totl", fontSize=10, fontName="Helvetica-Bold", textColor=DARK_BLUE, alignment=TA_RIGHT),
        tot_r=P("totr", fontSize=10, fontName="Helvetica-Bold", textColor=GREEN, alignment=TA_RIGHT, leading=14),
        grand=P("grand", fontSize=12, fontName="Helvetica-Bold", textColor=colors.white, alignment=TA_RIGHT),
        terms=P("terms", fontSize=8, fontName="Helvetica-Oblique", textColor=colors.HexColor("#555555"), alignment=TA_CENTER, leading=12),
        note=P("note", fontSize=8, fontName="Helvetica", textColor=colors.HexColor("#444444"), leading=11.5),
        note_b=P("noteb", fontSize=8, fontName="Helvetica-Bold", textColor=DARK_BLUE, leading=11.5),
        scope_l=P("scopel", fontSize=7, fontName="Helvetica-Bold", textColor=colors.HexColor("#888888"), leading=9),
        scope_v=P("scopev", fontSize=9, fontName="Helvetica", textColor=TEXT_DARK, leading=13),
        sec=P("sec", fontSize=11, fontName="Helvetica-Bold", textColor=colors.white),
        gold_l=P("goldl", fontSize=10, fontName="Helvetica-Bold", textColor=colors.white, alignment=TA_LEFT),
        gold_r=P("goldr", fontSize=10, fontName="Helvetica-Bold", textColor=colors.white, alignment=TA_RIGHT),
        contact=P("contact", fontSize=8, fontName="Helvetica", textColor=colors.HexColor("#444444"), alignment=TA_RIGHT, leading=12),
        footer=P("footer", fontSize=8, fontName="Helvetica", textColor=colors.HexColor("#999999"), alignment=TA_CENTER),
    )


def _header(S, date_text, label):
    logo = RLImage(LOGO, width=2.5 * inch, height=0.55 * inch)
    info = ("4410 W. Union Hills Dr. Ste 7-125, Glendale AZ 85308<br/>"
            "P: 623-688-8422  |  Services@BrooksFloorCovering.com  |  ROC #226840")
    h = Table([[logo, Paragraph(info, S["contact"])]], colWidths=[2.8 * inch, 4.4 * inch])
    h.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6), ("LEFTPADDING", (0, 0), (0, -1), 0),
        ("RIGHTPADDING", (1, 0), (1, -1), 0), ("LINEBELOW", (0, 0), (-1, -1), 2, DARK_BLUE),
    ]))
    g = Table([[Paragraph(label, S["gold_l"]), Paragraph(f"Date: {esc(date_text)}", S["gold_r"])]],
              colWidths=[3.6 * inch, 3.6 * inch])
    g.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), ACCENT_GOLD), ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6), ("LEFTPADDING", (0, 0), (0, -1), 12),
        ("RIGHTPADDING", (1, 0), (1, -1), 12),
    ]))
    return [h, Spacer(1, 5), g]


def _labeled_row(S, label, text, bold_label=None):
    t = Table([[Paragraph(label, S["scope_l"])], [Paragraph(text, S["scope_v"])]], colWidths=[W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GRAY),
        ("TOPPADDING", (0, 0), (-1, 0), 4), ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 2), ("BOTTOMPADDING", (0, 1), (-1, 1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 1), (-1, 1), 1, MID_GRAY), ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return t


def _section(S, sec, tax_rate):
    """Returns (flowables, section_total, taxable_total)."""
    items = sec["items"]
    four = any(i.get("qty") or i.get("unit_price") for i in items)
    cols = COLS4 if four else COLS2
    is_option = sec.get("option", False)

    rows, total, taxable = [], 0.0, 0.0
    for i in items:
        paras = [Paragraph(esc(i["desc"]), S["desc"])]
        for d in i.get("details", []):
            paras.append(Paragraph(esc(d), S["detail"]))
        if i.get("red_note"):
            paras.append(Paragraph(esc(i["red_note"]), S["red"]))
        amt = i.get("amount")
        if amt is not None:
            total += amt
            if i.get("taxable"):
                taxable += i.get("taxable_amount", amt)   # taxable_amount = material portion of a combined line
        amt_p = Paragraph(money(amt) if amt is not None else i.get("amount_text", ""), S["amt"])
        if four:
            rows.append([paras, Paragraph(esc(i.get("qty", "")), S["qty"]),
                         Paragraph(esc(i.get("unit_price", "")), S["qty"]), amt_p])
        else:
            rows.append([paras, amt_p])
    if is_option:
        # the option note is added automatically
        rows[-1][0].append(Paragraph("* Not included in the total", S["red"]))

    hdr = Table([[Paragraph(esc(sec["title"]), S["sec"])]], colWidths=[W])
    hdr.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), ACCENT_GOLD if is_option else MID_BLUE),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
    ]))
    heads = ([Paragraph("Description", S["ch"]), Paragraph("Qty", S["ch_r"]),
              Paragraph("Price", S["ch_r"]), Paragraph("Amount", S["ch_r"])]
             if four else [Paragraph("Description", S["ch"]), Paragraph("Amount", S["ch_r"])])
    col_hdr = Table([heads], colWidths=cols)
    col_hdr.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GRAY), ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (-1, 0), (-1, -1), 12), ("LINEBELOW", (0, 0), (-1, -1), 0.5, MID_GRAY),
        ("BOX", (0, 0), (-1, -1), 0.5, MID_GRAY),
    ]))
    body = Table(rows, colWidths=cols)
    body.setStyle(TableStyle([
        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (-1, 0), (-1, -1), 12),
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("BOX", (0, 0), (-1, -1), 0.5, MID_GRAY),
        ("LINEBELOW", (0, 0), (-1, -2), 0.5, MID_GRAY), ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BLUE),
    ]))

    sec_total = sec.get("total", total)
    flow = [hdr, col_hdr, body]
    if sec.get("show_total", True):
        label = sec.get("total_label") or f"{sec['title']} Total"
        tr = Table([[Paragraph(esc(label), S["tot_l"]), Paragraph(money(sec_total), S["tot_r"])]],
                   colWidths=COLS2)
        tr.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BLUE), ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7), ("LEFTPADDING", (0, 0), (-1, -1), 12),
            ("RIGHTPADDING", (-1, 0), (-1, -1), 12), ("LINEABOVE", (0, 0), (-1, 0), 1.5, MID_BLUE),
            ("BOX", (0, 0), (-1, -1), 0.5, MID_GRAY),
        ]))
        flow.append(tr)
    return flow, sec_total, taxable, is_option


def _grand(S, label, amount, dark=True):
    t = Table([[Paragraph(label, S["grand"] if dark else S["tot_l"]),
                Paragraph(money(amount) if isinstance(amount, (int, float)) else amount,
                          S["grand"] if dark else S["amt"])]], colWidths=COLS2)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), DARK_BLUE if dark else LIGHT_GRAY),
        ("TOPPADDING", (0, 0), (-1, -1), 10 if dark else 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10 if dark else 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (-1, 0), (-1, -1), 12),
        ("BOX", (0, 0), (-1, -1), 0.5, MID_GRAY),
    ]))
    return t


def build_estimate(job):
    S = _styles()
    out = job["output"]
    doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=0.65 * inch, rightMargin=0.65 * inch,
                            topMargin=0.45 * inch, bottomMargin=0.45 * inch)
    story = []
    story += _header(S, job["date"], job.get("doc_label", "Estimate"))

    # ── general info ─────────────────────────────────────────
    story += job_info_block(
        W, customer=job["customer"], phone=job.get("phone", ""), email=job.get("email", ""),
        job_address=job["job_address"], contact=job.get("contact"),
        customer_address=job.get("customer_address"), job_name=job.get("job_name"))
    if job.get("company_details"):
        story.append(_labeled_row(S, "Company Details (customer / contractor)", esc(job["company_details"])))
    if job.get("scope"):
        story.append(_labeled_row(S, "Scope of Work", esc(job["scope"])))
    story.append(Spacer(1, 10))

    # ── priced sections ──────────────────────────────────────
    grand, taxable_sum = 0.0, 0.0
    priced = [x for x in job["sections"] if not x.get("option")]
    for sec in job["sections"]:
        # a lone priced section doesn't need its own total row above the grand total
        if len(priced) == 1 and not sec.get("option") and "show_total" not in sec:
            sec = dict(sec, show_total=False)
        flow, sec_total, taxable, is_option = _section(S, sec, job.get("tax_rate"))
        story.append(KeepTogether(flow))
        story.append(Spacer(1, 10))
        if not is_option:
            grand += sec_total
            taxable_sum += taxable

    tax = round(taxable_sum * job["tax_rate"], 2) if job.get("tax_rate") else 0.0
    if tax:
        story.append(_grand(S, "Tax", tax, dark=False))
    grand_total = round(grand + tax, 2)
    story.append(_grand(S, job.get("total_label", "Total"), grand_total))
    dep = job.get("deposit_on_estimate")
    if dep:
        story.append(_grand(S, "Deposit", f"- {money(dep)}", dark=False))
        story.append(_grand(S, "Balance Due", grand_total - dep, dark=False))
    story.append(Spacer(1, 8))

    # ── terms, pricing notes, site requirements ──────────────
    terms = Table([[Paragraph(esc(job.get("terms_line", DEFAULT_TERMS)), S["terms"])]], colWidths=[W])
    terms.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GRAY), ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6), ("BOX", (0, 0), (-1, -1), 0.5, MID_GRAY),
    ]))
    story.append(terms)
    if job.get("pricing_notes"):
        story.append(Spacer(1, 4))
        story.append(Paragraph(f"<b>Pricing Notes:</b> {esc(job['pricing_notes'])}", S["note"]))
    req = job.get("site_requirements")
    if req:
        story.append(Spacer(1, 6))
        lines = [Paragraph(esc(req["title"]), S["note_b"])] + [Paragraph(esc(l), S["note"]) for l in req["lines"]]
        box = Table([[lines]], colWidths=[W])
        box.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GRAY), ("BOX", (0, 0), (-1, -1), 0.5, MID_GRAY),
            ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ]))
        story.append(box)
    story.append(Spacer(1, 8))

    # ── contract sign-off (A.R.S. 32-1158(A)) ────────────────
    deposit = job.get("deposit")
    if deposit is None and job.get("deposit_pct"):          # e.g. 0.5 -> 50% of the total
        deposit = round(grand_total * job["deposit_pct"], 2)
    story += contract_signoff(W, deposit, job.get("duration"),
                              job.get("start_date"), job.get("progress"))

    story.append(HRFlowable(width="100%", thickness=1, color=MID_GRAY))
    story.append(Spacer(1, 6))
    story.append(Paragraph("Brooks Floor Covering  |  brooksfloorcovering.com  |  ROC #226840  |  "
                           "Services@BrooksFloorCovering.com", S["footer"]))
    doc.build(story)

    # ── append T&C (and any extra documents) ─────────────────
    if job.get("append_tc", True):
        from pypdf import PdfReader, PdfWriter
        w = PdfWriter()
        for p in PdfReader(out).pages:
            w.add_page(p)
        for path in job.get("extra_pdfs", []) + [TC_PATH]:
            for p in PdfReader(path).pages:
                w.add_page(p)
        with open(out, "wb") as f:
            w.write(f)
    print(f"Done -> {out}  (total {money(grand_total)})")
    return grand_total
