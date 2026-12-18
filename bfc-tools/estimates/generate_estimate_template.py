"""BFC standard estimate template - copy this file, fill in JOB, run it.

    cp generate_estimate_template.py generate_estimate_<customer>.py

Every field below is optional unless marked REQUIRED. Leave a field as None (or delete it)
and it is not printed - except the contract fill-ins (customer_address, deposit, start_date,
duration, progress), which print as blank lines so they can be written in by hand.
"""
from bfc_estimate import SAME_AS_JOB, build_estimate

JOB = dict(
    output="/mnt/user-data/outputs/BFC Estimate Template.pdf",   # file names: spaces, no underscores
    date="Date of Estimate",                                      # REQUIRED, hardcoded at creation

    # ── who / where ──────────────────────────────────────────
    customer="Customer Name",                  # REQUIRED  (residential: the owner; commercial: the contractor)
    phone="000-000-0000",
    email="customer@email.com",
    contact="Contact Person",                  # only if different from the customer
    customer_address="456 Owner Mailing St, City, AZ 85000",
    #   SAME_AS_JOB  -> residential, owner lives at the job address
    #   "street, city" -> owner/contractor mailing address
    #   None -> blank line to fill in by hand
    company_details="Company Name | (000) 000-0000 | name@company.com | 100 Company St, City, ST 00000",
    #   contractor jobs: full company name / phone / email / address (optional)
    job_name="Job Name | Job #00000",          # e.g. "JLL - CyrusOne | Job #26839-2"
    job_address="123 Job Site Rd, Phoenix, AZ 85000",   # REQUIRED
    scope="Short description of the work and where.",

    # ── priced work ──────────────────────────────────────────
    # Each section: title, items, optional total / total_label / option.
    # Each item: desc, optional details (italic sub-lines), qty, unit_price, amount (number),
    #            taxable (True for materials when tax_rate is set), red_note.
    # Sections with option=True print in gold and are NOT added to the total.
    # A section's total is the sum of its item amounts unless you pass total=.
    sections=[
        dict(
            title="Main Work",
            items=[
                dict(desc="Furnish and install material, adhesive and freight",
                     details=["Includes material, adhesive and freight"],
                     qty="100 SF", unit_price="$0.00/SF", amount=0.00, taxable=True),
                dict(desc="Demo and disposal of existing flooring", amount=0.00),
                dict(desc="Description-only line (no price)"),
            ],
        ),
        dict(
            title="Option - Add-On",
            option=True,
            items=[dict(desc="Optional work not included in the total",
                        details=["100 SF @ $0.00/SF"], amount=0.00)],
        ),
    ],
    tax_rate=None,                             # e.g. 0.023458 -> tax on items marked taxable=True
    deposit_on_estimate=None,                  # e.g. 1000.00 -> shows Deposit and Balance Due under the total
    terms_line=("Terms: Deposit Required  |  Balance due upon completion  |  Pricing valid for 30 days  |  "
                "Does not include unforeseen conditions"),
    pricing_notes="What the price includes and excludes (stripping machine, excessive patching, etc.).",
    site_requirements=dict(                    # customer-specific rules (e.g. Creative Construction / JLL)
        title="Job Site Check-In / Check-Out Procedures",
        lines=["Text (preferred) or voicemail upon arrival and departure to: 000-000-0000",
               "Arrival: 1. Company Name 2. Technician name and number of techs on site 3. Job #",
               "PPE Requirements: Standard PPE on all projects, including safety vests and safety glasses."],
    ),

    # ── contract fill-ins (A.R.S. 32-1158) ───────────────────
    deposit=1000.00,                           # dollars; None = blank line
    start_date="January 5, 2027",              # None = blank line
    duration="3 working days",                 # None = blank line
    progress="None - balance due upon completion",   # progress payments / stages; None = blank line

    # ── attachments ──────────────────────────────────────────
    append_tc=True,                            # appends the 10 pt T&C with the Registrar notice
    extra_pdfs=[],                             # e.g. polished concrete acknowledgement
)

if __name__ == "__main__":
    build_estimate(JOB)
