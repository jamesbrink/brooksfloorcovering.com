from bfc_estimate import build_estimate

JOB = dict(
    output="/mnt/user-data/outputs/BFC Estimate Creative Construction JLL Google Chandler.pdf",
    date="October 26, 2026",
    customer="Creative Construction",
    phone="214-325-9531",
    email="",
    contact="Jeff Johnson",
    customer_address="1001 S. Main St. #10951, Kalispell, MT 59901",
    company_details="Creative Construction & Facilities Corporation | (888) 480-5333 | service@creativecorp.com",
    job_name="JLL - Google Chandler, AZ",
    job_address="2900 W Innovation St, Chandler, AZ 85286",
    scope=("Service elevator - demo existing resilient tile; sand wood subfloor to remove existing adhesive and "
           "prep for sheet vinyl installation; furnish and install Tarkett Melodia sheet vinyl (color TBD) "
           "including RollSmart adhesive. Work to be performed nights or weekends."),
    sections=[dict(
        title="Resilient Flooring - JLL Google Chandler, AZ",
        items=[
            dict(desc="Demo existing resilient tile"),
            dict(desc="Sand wood subfloor - remove existing adhesive and prep for sheet vinyl"),
            dict(desc="Furnish and install Tarkett Melodia sheet vinyl - color TBD", qty="6.5 YDS",
                 details=["Includes material, RollSmart adhesive and freight"]),
        ],
        total=1327.00, total_label="Total",
    )],
    terms_line=("Deposit required prior to ordering materials  |  Pricing valid for 30 days from date of estimate  |  "
                "Work to be performed nights or weekends"),
    pricing_notes=("Price includes standard demo and subfloor sanding. Does not include stripping machine or excessive "
                   "labor. Does not include excessive patching or self-leveler. Color selection required prior to "
                   "material order."),
    site_requirements=dict(
        title="Job Site Check-In / Check-Out Procedures",
        lines=["Text (preferred) or voicemail upon arrival and departure to: 951-420-7102",
               "Arrival: 1. Company Name 2. Technician name & # of techs on site 3. Job #",
               "Departure: 1. Job # 2. Completion status (100% complete, return visit needed, etc.) "
               "3. Text pictures of completed work to 951-420-7102",
               "PPE Requirements: Standard PPE required on all projects, including safety vests and safety glasses. "
               "Hard hats required for ALL lift work."],
    ),
    deposit=None, start_date=None, duration=None, progress=None,   # fill in per job
)

if __name__ == "__main__":
    build_estimate(JOB)
