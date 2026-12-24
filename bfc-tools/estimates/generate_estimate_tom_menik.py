from bfc_estimate import SAME_AS_JOB, build_estimate

RR = [("Remove and replace 6 grab bars", 900),
      ("Remove and replace 1 towel rack", 150),
      ("Remove and replace shower trim", 50),
      ("Remove and replace shower head", 50),
      ("Remove and replace wand and mount", 150),
      ("Remove and replace 1 toilet", 75),
      ("Remove and replace 1 bench in shower", 150),
      ("Remove and replace 1 vanity with 4\" splash", 350),
      ("Disconnect and replumb 2 sinks", 600)]
RR_TOTAL = float(sum(a for _, a in RR))
ITEMIZED = False   # True prints each remove-and-replace line with its own price


def rr_items():
    return [dict(desc=d, amount=(a if ITEMIZED else None)) for d, a in RR]


SF_TILE_WALL = 123      # Marvel Calacatta Apuano 12x24, shower walls to 8 ft
JOB = dict(
    output="/mnt/user-data/outputs/BFC Estimate Tom Menik 6157 E Brilliant Sky Dr Scottsdale.pdf",
    date="December 23, 2026",
    customer="Tom Menik",
    phone="818-424-8524",
    email="tfmenik@gmail.com",
    customer_address=SAME_AS_JOB,
    job_address="6157 East Brilliant Sky Drive, Scottsdale, AZ 85266",
    scope="Bathroom — Demo, Barrier-Free Shower, Bathroom Floor Tile",
    sections=[
        dict(title="Remove and Replace", items=rr_items(), total=RR_TOTAL),
        dict(title="Demo", items=[
            dict(desc="Demo shower walls and pan", details=["Try to reuse existing drain"], amount=2200),
            dict(desc="Demo bathroom floor, closet and water closet — 150 sqft", amount=450),
        ]),
        dict(title="Tile Selection", items=[
            dict(desc="Furnish Arizona Tile Marvel Calacatta Apuano Polished 12x24 — shower walls",
                 qty="123 sqft", unit_price="$5.15/sqft", amount=round(123 * 5.15, 2), taxable=True),
            dict(desc="Furnish Arizona Tile Marvel Calacatta Apuano Polished 3x12 matching bullnose — shower trim",
                 qty="70 pcs", unit_price="$4.30/ea", amount=round(70 * 4.30, 2), taxable=True),
            dict(desc="Furnish Arizona Tile Industrial Ivory 2x2 mosaic — shower floor/pan",
                 qty="28 pcs", unit_price="$10.37/ea", amount=round(28 * 10.37, 2), taxable=True),
            dict(desc="Furnish Arizona Tile Industrial Ivory 12x24 — bathroom floor",
                 qty="165 sqft", unit_price="$3.93/sqft", amount=round(165 * 3.93, 2), taxable=True),
        ]),
        dict(title="Shower", items=[dict(
            desc="Prep shower-pan, liner, drain, walls, waterproofing, install tile and bullnose trim — barrier-free (curbless) shower",
            details=["Tile to be installed 8 feet high on shower walls and shower pan, includes install of bullnose trim",
                     "Includes prep, backerboard, building shower pan, deck mud, waterproofing, setting materials"],
            amount=123 * 30 + 850 + 500)]),
        dict(title="Tile Install", items=[
            dict(desc="Install Arizona Tile Industrial Ivory 12x24 — bathroom floor",
                 details=["Includes thinset and grout"],
                 qty="165 sqft", unit_price="$4.25/sqft", amount=round(165 * 4.25, 2))]),
    ],
    tax_rate=0.10,     # 10% of the tile cost only, per Josh
    terms_line=("Terms: Deposit Required  |  Balance due upon completion  |  Pricing valid for 30 days  |  "
                "Does not include framing, leveling, or anti-fracture membrane  |  "
                "Does not include moving shower plumbing or installing new valves or drain  |  "
                "Not responsible for breakage of 4\" backsplash  |  "
                "Shower glass to be removed and reinstalled by others"),
    deposit_pct=0.5,                 # 50% deposit
    start_date=None,                 # not set yet
    duration="Approximately 2 weeks",
    progress="If extra prep or work is approved, paid upon execution",
)

if __name__ == "__main__":
    base = JOB["output"]
    ITEMIZED = False                       # main copy: remove-and-replace shown as one total
    JOB["sections"][0]["items"] = rr_items()
    build_estimate(JOB)
    ITEMIZED = True                        # second copy: each line with its price
    JOB["sections"][0]["items"] = rr_items()
    JOB["output"] = base.replace(".pdf", " Itemized.pdf")
    build_estimate(JOB)
