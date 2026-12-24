from bfc_estimate import SAME_AS_JOB, build_estimate

SF_TILE_WALL = 123      # Marvel Calacatta Apuano 12x24, shower walls to 8 ft
JOB = dict(
    output="/mnt/user-data/outputs/BFC Estimate Tom Menik 6157 E Brilliant Sky Dr Scottsdale.pdf",
    date="December 23, 2026",
    customer="Tom Menik",
    phone="818-424-8524",
    email="tfmenik@gmail.com",
    customer_address=SAME_AS_JOB,
    job_address="6157 East Brilliant Sky Drive, Scottsdale, AZ",
    scope="Bathroom — Demo, Barrier-Free Shower, Bathroom Floor Tile",
    sections=[
        dict(title="Demo", items=[dict(
            desc="Demo shower, bathroom floor, closet and water closet; remove and replace fixtures, vanity and sinks",
            details=["Demo shower walls and pan",
                     "Demo bathroom floor, closet and water closet — 150 sqft",
                     "Remove and replace: 6 grab bars, 1 towel rack, shower trim, shower head, wand and mount",
                     "Remove and replace: 1 toilet, 1 bench in shower, 1 vanity with 4\" splash",
                     "Disconnect and replumb 2 sinks",
                     "Try to reuse existing drain"],
            amount=200 + 150 + 50 + 50 + 150 + 75 + 150 + 350 + 650 + 2200 + 450)]),
        dict(title="Shower", items=[dict(
            desc="Build barrier-free (curbless) shower — pan, waterproofing, bench, install tile and bullnose trim",
            details=["Tile to be installed 8 feet high on shower walls and on shower pan",
                     "Includes shower pan and setting materials",
                     "Includes install of bullnose trim"],
            amount=123 * 30 + 850 + 500)]),
        dict(title="Tile Selection", items=[
            dict(desc="Furnish Arizona Tile Marvel Calacatta Apuano Polished 12x24 — shower walls",
                 qty="123 sqft", unit_price="$5.15/sqft", amount=round(123 * 5.15, 2), taxable=True),
            dict(desc="Furnish Arizona Tile 3x12 matching bullnose — shower trim",
                 qty="70 pcs", unit_price="$4.30/ea", amount=round(70 * 4.30, 2), taxable=True),
            dict(desc="Furnish Arizona Tile Industrial Ivory 2x2 mosaic — shower floor/pan",
                 qty="28 pcs", unit_price="$10.37/ea", amount=round(28 * 10.37, 2), taxable=True),
            dict(desc="Furnish Arizona Tile Industrial Ivory 12x24 — bathroom floor",
                 qty="165 sqft", unit_price="$3.93/sqft", amount=round(165 * 3.93, 2), taxable=True),
        ]),
        dict(title="Tile Install", items=[
            dict(desc="Install Arizona Tile Industrial Ivory 12x24 — bathroom floor",
                 details=["Includes thinset and grout"],
                 qty="165 sqft", unit_price="$4.25/sqft", amount=round(165 * 4.25, 2))]),
    ],
    tax_rate=0.10,     # 10% of the tile cost only, per Josh
    terms_line=("Terms: Deposit Required  |  Balance due upon completion  |  Pricing valid for 30 days  |  "
                "Does not include moving shower plumbing or installing new valves or drain  |  "
                "Not responsible for breakage of 4\" backsplash"),
    deposit=None, start_date=None, duration=None, progress=None,   # fill in per job
)

if __name__ == "__main__":
    build_estimate(JOB)
