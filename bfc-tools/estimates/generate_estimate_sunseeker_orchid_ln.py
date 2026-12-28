"""Estimate - SunSeeker Rentals & Property Management - 921 E Orchid Ln, Chandler (carpet)."""
from bfc_estimate import build_estimate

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
                dict(desc="Furnish and install Mohawk Pet Premier Claws I - color: Sandy Beach with 6# 7/16 pad",
                     details=["Living room, master bedroom, master closet, bedroom 1, bedroom 2, bedroom 3",
                              "Includes demo and haul away of existing carpet and pad",
                              "120.66 yds @ $34.00/yd"],
                     qty="120.66", unit_price="$34.00/yd", amount=round(120.66 * 34.00, 2), taxable=True),
            ],
        ),
    ],
    tax_rate=0.023458,     # same effective rate as Mary Feininger: applied to the whole pre-tax total
    terms_line="Terms: Balance due upon completion  |  Pricing valid for 30 days  |  Does not include unforeseen conditions",
    deposit=None, start_date=None, duration=None, progress=None,
    append_tc=True,
)

if __name__ == "__main__":
    build_estimate(JOB)
