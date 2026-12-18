from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
from reportlab.platypus import Image as RLImage
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY

OUTPUT = "/mnt/user-data/outputs/BFC_Terms_and_Conditions_Updated.pdf"

DARK_BLUE   = colors.HexColor("#1A3A5C")
MID_BLUE    = colors.HexColor("#2E6DA4")
LIGHT_BLUE  = colors.HexColor("#EAF2FB")
ACCENT_GOLD = colors.HexColor("#C8922A")
LIGHT_GRAY  = colors.HexColor("#F5F5F5")
MID_GRAY    = colors.HexColor("#CCCCCC")
TEXT_DARK   = colors.HexColor("#1C1C1C")

doc = SimpleDocTemplate(
    OUTPUT, pagesize=letter,
    leftMargin=0.65*inch, rightMargin=0.65*inch,
    topMargin=0.5*inch, bottomMargin=0.5*inch,
)

styles = getSampleStyleSheet()

# Styles
logo = RLImage("/home/claude/bfc_logo_final.jpg", width=2.5*inch, height=0.55*inch)
contact_style = ParagraphStyle("CS", parent=styles["Normal"],
    fontSize=8, fontName="Helvetica", textColor=colors.HexColor("#444444"), alignment=TA_RIGHT, leading=12)
contact_info = (
    "4410 W. Union Hills Dr. Ste 7-125, Glendale AZ 85308<br/>"
    "P: 623-688-8422  |  Services@BrooksFloorCovering.com  |  ROC #226840"
)

heading  = ParagraphStyle("H",  parent=styles["Normal"], fontSize=10, fontName="Helvetica-Bold",   textColor=colors.white,    spaceAfter=0)
body     = ParagraphStyle("B",  parent=styles["Normal"], fontSize=8.2, fontName="Helvetica",        textColor=TEXT_DARK,       leading=12, spaceAfter=3, alignment=TA_JUSTIFY)
body_b   = ParagraphStyle("BB", parent=styles["Normal"], fontSize=8.2, fontName="Helvetica-Bold",   textColor=TEXT_DARK,       leading=12, spaceAfter=2)
bullet   = ParagraphStyle("BU", parent=styles["Normal"], fontSize=8.2, fontName="Helvetica",        textColor=TEXT_DARK,       leading=12, leftIndent=14, spaceAfter=2, alignment=TA_JUSTIFY)
sub_bull = ParagraphStyle("SB", parent=styles["Normal"], fontSize=8.2, fontName="Helvetica",        textColor=TEXT_DARK,       leading=12, leftIndent=28, spaceAfter=2, alignment=TA_JUSTIFY)
notice_bold = ParagraphStyle("NB", parent=styles["Normal"], fontSize=10, fontName="Helvetica-Bold", textColor=TEXT_DARK, leading=13, spaceAfter=3)
new_tag  = ParagraphStyle("NT", parent=styles["Normal"], fontSize=7,   fontName="Helvetica-Bold",   textColor=ACCENT_GOLD,     leading=10)

story = []
W = 7.2*inch  # 8.5 - 2×0.65 margins

# ── HEADER ───────────────────────────────────────────────────────────────────
header_table = Table([[logo, Paragraph(contact_info, contact_style)]], colWidths=[2.8*inch, 4.4*inch])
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
story.append(Spacer(1, 7))

# Title bar
title_table = Table([[Paragraph("Standard Terms and Conditions of Service", heading)]], colWidths=[W])
title_table.setStyle(TableStyle([
    ("BACKGROUND",    (0,0),(-1,-1), DARK_BLUE),
    ("TOPPADDING",    (0,0),(-1,-1), 8),
    ("BOTTOMPADDING", (0,0),(-1,-1), 8),
    ("LEFTPADDING",   (0,0),(-1,-1), 14),
]))
story.append(title_table)
story.append(Spacer(1, 7))

def section(title, is_new=False):
    t = Table([[
        Paragraph(title, ParagraphStyle("SH", parent=styles["Normal"], fontSize=9, fontName="Helvetica-Bold", textColor=colors.white)),
    ]], colWidths=[7.2*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,-1), MID_BLUE),
        ("TOPPADDING",    (0,0),(-1,-1), 5),
        ("BOTTOMPADDING", (0,0),(-1,-1), 5),
        ("LEFTPADDING",   (0,0),(-1,-1), 12),
        ("RIGHTPADDING",  (-1,0),(-1,-1), 8),
        ("VALIGN",        (0,0),(-1,-1), "MIDDLE"),
    ]))
    return t

def light_box(*paragraphs):
    rows = [[p] for p in paragraphs]
    t = Table(rows, colWidths=[W])
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,-1), LIGHT_GRAY),
        ("TOPPADDING",    (0,0),(-1,-1), 5),
        ("BOTTOMPADDING", (0,0),(-1,-1), 5),
        ("LEFTPADDING",   (0,0),(-1,-1), 12),
        ("RIGHTPADDING",  (0,0),(-1,-1), 12),
        ("LINEBELOW",     (0,-1),(-1,-1), 0.5, MID_GRAY),
    ]))
    return t

# ── ACCEPTANCE ───────────────────────────────────────────────────────────────
story.append(KeepTogether([
    section("ACCEPTANCE OF TERMS"),
    light_box(
        Paragraph("Acceptance of a proposal, signing of an estimate, or payment of a deposit constitutes full and unconditional acceptance of these Standard Terms and Conditions of Service. These terms are binding on both parties and supersede any prior verbal agreements.", body),
    ),
    Spacer(1, 7),
]))

# ── ASSUMPTIONS ──────────────────────────────────────────────────────────────
story.append(KeepTogether([
    section("ASSUMPTIONS"),
    light_box(
        Paragraph("Assumes location is closed with work being performed during normal business hours. Slab must be accepted by Brooks Floor Covering prior to start of work; all patching, filling, saw-cutting, core drilling, and other procedures that affect the concrete must have been completed before commencement. Sloping to drains, ramps, or other elevation changes — if sloping is required, it will be done in the concrete. Customer to provide 110 power, adequate lighting, uninhibited access, dumpsters, and achievable climate control for acclimation if required by the product manufacturer. Grinding takes place prior to installation of door frames, doors, trim, cabinets, storefront/office glass and track, base, servers, equipment, fixtures, sinks, counters, toilets, flooring, and wall tile. Floor to be scraped free of drywall mud, paint, adhesives, and mortars; cleared of debris, trades, tools, and materials; and broom swept before commencement. Doors to be removed prior to arrival and commencement of work.", body),
        Paragraph("1 mobilization included.", body),
    ),
    Spacer(1, 7),
]))

# ── EXCLUSIONS ───────────────────────────────────────────────────────────────
story.append(KeepTogether([
    section("EXCLUSIONS (UNLESS NOTED OTHERWISE IN PROPOSAL)"),
    light_box(
        Paragraph("This proposal specifically does not include:", body_b),
        Paragraph("<b>Moisture &amp; Substrate:</b>  Remediation of concrete moisture emissions if above manufacturer's limits; remediation of oil, grease, penetrating sealers, curing compounds, or other concrete contaminants; moisture/bond/alkalinity testing; waterproofing; crack isolation membranes. A clean, solid concrete substrate with no coatings — including residual coatings and curing sealers — is assumed.", bullet),
        Paragraph("<b>Floor Preparation:</b>  Slab repair, crack and divot filling; grinding of high spots; extensive floor preparation; underlayment; self-leveler and priming; grout coats; expansion joint fill/sealants; excessive thinset or setting material; extra coats or chemical applications beyond what is listed in the proposal.", bullet),
        Paragraph("<b>Scheduling &amp; Access:</b>  Night, weekend, or after-hours scheduling; separate mobilizations for mock-ups, delays, or unforeseen circumstances.", bullet),
        Paragraph("<b>Site Conditions:</b>  Temperature control, heating, cooling, or ventilation; lighting; dumpsters; furniture or appliance moving; electrical work; scaffolding or lifting equipment; protection of surrounding areas, surfaces, and finishes.", bullet),
        Paragraph("<b>Post-Installation:</b>  Post-installation cleaning or protection of finished flooring; waxing; gloss &amp; slip meter testing; any paint or drywall touch-ups or repairs; cabinet touch-ups or repairs of any kind.", bullet),
        Paragraph("<b>Door &amp; Trim Work:</b>  R&amp;R of doors; trimming doors due to flooring height differences; R&amp;R of any type of trim, moldings, base, or transition strips.", bullet),
    ),
    Spacer(1, 7),
]))

# ── CONTROL JOINTS ───────────────────────────────────────────────────────────
story.append(KeepTogether([
    section("CONTROL JOINTS"),
    light_box(
        Paragraph("When joint filler is not excluded or priced separately, Brooks Floor Covering will fill ¼ inch or smaller saw-cut control joints that are in good repair with squared-off shoulders. Repairing control joints prior to filling is extra work beyond the base bid. Movement in joints resulting in failure of filling compound, cracking, or pulling away is not warranted.", body),
    ),
    Spacer(1, 7),
]))

# ── INCIDENTAL DISTURBANCE NOTICE ────────────────────────────────────────────
story.append(KeepTogether([
    section("INCIDENTAL DISTURBANCE NOTICE"),
    light_box(
        Paragraph("Flooring installation, demolition, concrete grinding, polishing, epoxy application, and other services performed by Brooks Floor Covering may require working in close proximity to existing walls, base, trim, moldings, transition strips, cabinets, and painted surfaces. Brooks Floor Covering takes reasonable care to minimize disturbance to adjacent surfaces; however, minor incidental damage — including but not limited to paint scuffing, drywall nicks, cracked or broken base or trim during removal and replacement, and cabinet finish disturbance — is a normal and foreseeable result of flooring work.", body),
        Paragraph("Brooks Floor Covering is not responsible for any touch-up, repair, or replacement of paint, drywall, cabinetry, doors, trim, base, or moldings resulting from the performance of flooring services. Customer accepts this condition as part of the scope of work.", body),
    ),
    Spacer(1, 7),
]))

# ── HIDDEN CONDITIONS ─────────────────────────────────────────────────────────
story.append(KeepTogether([
    section("HIDDEN & UNFORESEEN CONDITIONS"),
    light_box(
        Paragraph("Proposals are based on conditions visible and accessible at the time of bidding. Hidden or unforeseen conditions discovered during the course of work — including but not limited to asbestos-containing materials, plumbing, floor leveling requirements, anti-fracture membrane needs, floor or wall framing, or additional flooring layers, coatings, or adhesive discovered upon demolition — may require additional work and cost beyond the base bid. Brooks Floor Covering will notify the customer upon discovery, and any required additional work will be subject to a written change order.", body),
    ),
    Spacer(1, 7),
]))

# ── ACCLIMATION ──────────────────────────────────────────────────────────────
story.append(KeepTogether([
    section("ACCLIMATION"),
    light_box(
        Paragraph("Acclimation is recommended for certain flooring products prior to installation. Customer is responsible for ensuring proper acclimation conditions are met per the manufacturer's specifications. Brooks Floor Covering is not responsible for failures related to improper acclimation where acclimation was the customer's responsibility or was not feasible at the time of installation. Acclimation-related failures are excluded from the Workmanship Warranty.", body),
    ),
    Spacer(1, 7),
]))

# ── MATERIAL VARIATION ────────────────────────────────────────────────────────
story.append(KeepTogether([
    section("MATERIAL VARIATION"),
    light_box(
        Paragraph("Natural and manufactured flooring materials — including but not limited to hardwood, tile, stone, carpet, and luxury vinyl — may exhibit variation in color, shade, texture, and pattern between dye lots, batches, or individual pieces. Brooks Floor Covering is not responsible for variation inherent to the material itself. Material variation should be identified and considered prior to ordering, as color, shade, and dye lot acceptance cannot be determined once materials have been procured, paid for, and delivered to the job site.", body),
    ),
    Spacer(1, 7),
]))

# ── MATERIAL PRICE ESCALATION ─────────────────────────────────────────────────
story.append(KeepTogether([
    section("MATERIAL PRICE ESCALATION", is_new=True),
    light_box(
        Paragraph("Prices quoted in any proposal are valid for thirty (30) days from the date of the estimate. If a deposit is not received and materials are not ordered within that period, pricing is subject to change based on current supplier pricing at the time of ordering. Brooks Floor Covering is not responsible for price increases due to market conditions, supply chain disruptions, or supplier changes beyond our control.", body),
    ),
    Spacer(1, 7),
]))

# ── MATERIALS SUPPLIED BY OTHERS ─────────────────────────────────────────────
story.append(KeepTogether([
    section("FINISH MATERIAL & SUNDRIES SUPPLIED BY OTHERS"),
    light_box(
        Paragraph("Brooks Floor Covering assumes no responsibility for material not supplied by Brooks Floor Covering. The selection, supply, performance, suitability, or future condition of any material — whether newly supplied or pre-existing — is the sole responsibility of the customer and the material supplier. Material failure and/or associated costs shall remain the sole responsibility of the customer and the material supplier.", body),
    ),
    Spacer(1, 7),
]))

# ── WORKMANSHIP WARRANTY ─────────────────────────────────────────────────────
story.append(KeepTogether([
    section("WORKMANSHIP WARRANTY"),
    light_box(
        Paragraph("Brooks Floor Covering warrants installation workmanship. This warranty excludes:", body),
        Paragraph("• Substrate movement", bullet),
        Paragraph("• Moisture-related failures", bullet),
        Paragraph("• Structural defects", bullet),
        Paragraph("• Manufacturer defects", bullet),
        Paragraph("• Improper maintenance or abuse", bullet),
        Paragraph("• Acclimation-related issues", bullet),
        Paragraph("Manufacturer warranties apply to product performance.", body),
    ),
    Spacer(1, 7),
]))

# ── RIGHT TO CURE ─────────────────────────────────────────────────────────────
story.append(KeepTogether([
    section("RIGHT TO CURE", is_new=True),
    light_box(
        Paragraph("Customer agrees to give Brooks Floor Covering prompt written notice of any alleged defect or workmanship concern after discovering it, and a reasonable opportunity to inspect and correct any valid defect before other remedies are pursued. Nothing in this section limits the Customer's right to file a complaint with the Arizona Registrar of Contractors.", body),
        Paragraph("NOTICE: The property owner has the right to file a written complaint with the Arizona Registrar of Contractors for an alleged violation of A.R.S. &sect; 32-1154(A). Registrar of Contractors: 602-542-1525, roc.az.gov. Complaints must be made within the applicable time period set forth in A.R.S. &sect; 32-1162(A).", notice_bold),
    ),
    Spacer(1, 7),
]))

# ── CHANGE ORDERS ─────────────────────────────────────────────────────────────
story.append(KeepTogether([
    section("CHANGE ORDERS", is_new=True),
    light_box(
        Paragraph("Any changes, additions, or modifications to the scope of work described in the original proposal must be agreed upon in writing and signed by both parties prior to commencement of the changed work. Verbal authorizations will not be honored. Additional work performed pursuant to a written change order will be billed at Brooks Floor Covering's then-current rates.", body),
    ),
    Spacer(1, 7),
]))

# ── PAYMENT TERMS ────────────────────────────────────────────────────────────
story.append(KeepTogether([
    section("PAYMENT TERMS"),
    light_box(
        Paragraph("Final balance is due upon completion of work unless alternate payment terms are expressly stated in writing in the proposal. Brooks Floor Covering reserves the right to suspend or discontinue work on any project where payment is not received as agreed.", body),
    ),
    Spacer(1, 7),
]))

# ── DEPOSIT, ORDERING & CANCELLATION ─────────────────────────────────────────
story.append(KeepTogether([
    section("DEPOSIT, ORDERING & CANCELLATION POLICY"),
    light_box(
        Paragraph("A deposit is required to secure project scheduling and authorize procurement of materials. Upon receipt of the deposit, Brooks Floor Covering may reserve installation dates, allocate labor, procure materials, conduct planning, and begin administrative processing of the project.", body),
        Paragraph("Deposit refunds are not automatic and will be calculated based on actual costs incurred at the time cancellation is received. Any refund issued may be reduced by:", body),
        Paragraph("• Restocking fees", bullet),
        Paragraph("• Return shipping or freight charges", bullet),
        Paragraph("• Supplier penalties", bullet),
        Paragraph("• Non-returnable material costs", bullet),
        Paragraph("• Credit card processing fees (if applicable)", bullet),
        Paragraph("• Reasonable compensation for services already performed, including but not limited to: estimating, travel, site visits, field measurements, design consultation, administrative processing, project management, and scheduling and labor allocation.", bullet),
    ),
    Spacer(1, 7),
]))

# ── LIMITATION OF LIABILITY ───────────────────────────────────────────────────
story.append(KeepTogether([
    section("LIMITATION OF LIABILITY", is_new=True),
    light_box(
        Paragraph("To the fullest extent permitted by law, Brooks Floor Covering's total liability to the customer for any and all claims arising out of or related to services performed under this agreement shall not exceed the total amount paid by the customer under the applicable proposal. In no event shall Brooks Floor Covering be liable for any consequential, incidental, indirect, special, or punitive damages, including but not limited to loss of business, loss of revenue, or loss of use, even if advised of the possibility of such damages.", body),
    ),
    Spacer(1, 7),
]))

# ── DISPUTE RESOLUTION + ACCLIMATION + FOOTER (keep together on same page) ───
story.append(KeepTogether([
    section("GOVERNING LAW, DISPUTE RESOLUTION & ATTORNEY'S FEES"),
    light_box(
        Paragraph("This agreement shall be governed by and construed in accordance with the laws of the State of Arizona. Any legal action arising out of this agreement shall be brought exclusively in the state or federal courts located in Maricopa County, Arizona, and both parties consent to personal jurisdiction in such courts.", body),
        Paragraph("In the event of any dispute, the parties agree to first attempt resolution through good-faith negotiation within thirty (30) days of written notice. If unresolved, either party may pursue their claim in the appropriate court in Maricopa County, Arizona. The prevailing party shall be entitled to recover its reasonable attorney's fees, court costs, and related expenses from the non-prevailing party.", body),
    ),
    Spacer(1, 20),
    # ── SIGNATURE BLOCK ──────────────────────────────────────────────────────
    Paragraph("CUSTOMER ACKNOWLEDGMENT", ParagraphStyle("SigH", parent=styles["Normal"],
        fontSize=8, fontName="Helvetica-Bold", textColor=colors.HexColor("#555555"), spaceAfter=4)),
    Paragraph(
        "By signing below, Customer acknowledges having read, understood, and agreed to all Standard Terms and Conditions of Service set forth in this document.",
        ParagraphStyle("SigB", parent=styles["Normal"], fontSize=7.5, fontName="Helvetica",
            textColor=colors.HexColor("#555555"), leading=11, spaceAfter=18)),
    Table([
        [
            Paragraph("Customer Signature", ParagraphStyle("SL", parent=styles["Normal"], fontSize=7.5, fontName="Helvetica", textColor=colors.HexColor("#888888"))),
            Paragraph("Print Name", ParagraphStyle("SL", parent=styles["Normal"], fontSize=7.5, fontName="Helvetica", textColor=colors.HexColor("#888888"))),
            Paragraph("Date", ParagraphStyle("SL", parent=styles["Normal"], fontSize=7.5, fontName="Helvetica", textColor=colors.HexColor("#888888"))),
        ],
        [Paragraph(" ", body), Paragraph(" ", body), Paragraph(" ", body)],
    ], colWidths=[3.2*inch, 2.4*inch, 1.6*inch],
    style=TableStyle([
        ("LINEABOVE",     (0,0),(-1,0), 0.5, MID_GRAY),
        ("TOPPADDING",    (0,0),(-1,0), 3),
        ("BOTTOMPADDING", (0,0),(-1,0), 0),
        ("TOPPADDING",    (0,1),(-1,1), 14),
        ("LINEABOVE",     (0,1),(-1,1), 0.5, MID_GRAY),
        ("BOTTOMPADDING", (0,1),(-1,1), 3),
    ])),
    Spacer(1, 20),
    HRFlowable(width="100%", thickness=1, color=MID_GRAY),
    Spacer(1, 5),
    Paragraph(
        "Brooks Floor Covering  |  brooksfloorcovering.com  |  ROC #226840  |  For questions contact Services@BrooksFloorCovering.com",
        ParagraphStyle("Ft", parent=styles["Normal"], fontSize=7.5, fontName="Helvetica",
            textColor=colors.HexColor("#999999"), alignment=TA_CENTER)
    ),
]))

doc.build(story)
print("T&C done.")
