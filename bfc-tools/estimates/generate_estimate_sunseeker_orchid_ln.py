"""Estimate - SunSeeker Rentals & Property Management - 921 E Orchid Ln, Chandler (carpet)."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from bfc_estimate import build_estimate

HERE = os.path.dirname(os.path.abspath(__file__))
COLOR_PAGE = "/tmp/sunseeker_color_page.pdf"


def make_color_page(path):
    """One page: carpet color chart with a line for the customer's selection."""
    c = canvas.Canvas(path, pagesize=letter)
    w, h = letter
    c.setFillColor(colors.HexColor("#1A3A5C")); c.rect(0, h - 0.9 * inch, w, 0.9 * inch, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 16)
    c.drawString(0.65 * inch, h - 0.5 * inch, "Carpet Color Selection - Mohawk Pet Premier Claws I")
    c.setFont("Helvetica", 9)
    c.drawString(0.65 * inch, h - 0.68 * inch, "921 E Orchid Ln, Chandler, AZ 85225  |  Colors in pictures can vary - physical sample available")
    c.drawString(0.65 * inch, h - 0.82 * inch, "Every color shown is available in Claws I and Claws II. This estimate is priced for Claws I.")
    from PIL import Image as _I
    _w, _h = _I.open(os.path.join(HERE, 'carpet_colors_mohawk_pet_premier_claws.jpg')).size
    ih = 9.0 * inch; iw = ih * _w / _h
    c.drawImage(os.path.join(HERE, "carpet_colors_mohawk_pet_premier_claws.jpg"), (w - iw) / 2, h - 0.9 * inch - 0.1 * inch - ih, iw, ih)
    c.setFillColor(colors.HexColor("#1C1C1C")); c.setFont("Helvetica-Bold", 10)
    c.drawString(0.65 * inch, 0.55 * inch, "Color selected:")
    c.line(1.85 * inch, 0.53 * inch, 5.2 * inch, 0.53 * inch)
    c.drawString(5.4 * inch, 0.55 * inch, "Date:")
    c.line(5.85 * inch, 0.53 * inch, w - 0.65 * inch, 0.53 * inch)
    c.save()


make_color_page(COLOR_PAGE)

JOB = dict(
    output="/mnt/user-data/outputs/BFC Estimate SunSeeker Rentals 921 E Orchid Ln Chandler.pdf",
    date="December 28, 2026",
    customer="SunSeeker Rentals &amp; Property Management",
    phone="623-248-1929",
    email="ariel.sunseeker@gmail.com",
    contact="Ariel Jaron",
    customer_address="560 N. Bullard Ave. Ste. 51, Goodyear, AZ 85338",
    job_address="921 E Orchid Ln, Chandler, AZ 85225",
    scope="Furnish and install carpet with pad: living room, master bedroom, master closet, bedrooms 1, 2 and 3.",
    sections=[
        dict(
            title="Carpet",
            items=[
                dict(desc="Furnish and install Mohawk Pet Premier Claws I - color: TBD (to be determined) with 6# 7/16 pad",
                     details=["Mohawk EverStrand PET fiber, 43 oz face weight",
                              "Living room, master bedroom, master closet, bedroom 1, bedroom 2, bedroom 3",
                              "Includes demo and haul away of existing carpet and pad",
                              "120.66 yds @ $34.00/yd"],
                     qty="120.66", unit_price="$34.00/yd", amount=round(120.66 * 34.00, 2),
                     taxable=True, taxable_amount=round(120.66 * 28.00, 2)),   # carpet portion $28/yd; labor $6/yd not taxed
            ],
        ),
    ],
    tax_rate=0.078,        # Chandler combined rate 7.8% (5.6 state + 0.7 county + 1.5 city), on marked-up carpet only
    terms_line="Terms: Deposit Required  |  Balance due upon completion  |  Pricing valid for 30 days  |  Does not include unforeseen conditions, for example re-tack stripping, patching, ramping/floating",
    deposit_pct=0.5, start_date=None, duration="1-2 days", progress=None,
    append_tc=True,
    extra_pdfs=[COLOR_PAGE],      # color chart page, goes before the T&C
)

if __name__ == "__main__":
    build_estimate(JOB)
