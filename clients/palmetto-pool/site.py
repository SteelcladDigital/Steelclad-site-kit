"""Palmetto Pool Solutions — client config for Steelclad Site Kit.
Service-area business (no storefront). Build: python3 build.py palmetto-pool"""
import glob as _glob, os as _os, re as _re

# Old GHL blog paths: every post was also reachable at /posts/<slug> and /blog/<slug>.
# Read the slugs from posts/*.md so new posts get both redirects automatically.
_POST_SLUGS = sorted({m.group(1).strip() for f in _glob.glob(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "posts", "*.md"))
                      for m in [_re.search(r"^slug:\s*(.+)$", open(f, encoding="utf-8").read(), _re.M)] if m})
OLD_POST_PATHS = [(f"/{base}/{s}", f"/post/{s}/") for s in _POST_SLUGS for base in ("posts", "blog")]

# ---------------------------------------------------------------- PLANS
# NOTE: plan names/inclusions are a PROPOSAL built from services already on the
# current site. Confirm with Mike before launch. Prices intentionally omitted.
PLANS = [
    {
        "slug": "balance",
        "why": "You enjoy cleaning the pool yourself. Balance puts the chemistry in a CPO-certified pro's hands so the water stays safe and clear between your own skimming and vacuuming.",
        "name": "Balance",
        "tag": "Chemistry only",
        "for": "You like to skim and vacuum yourself, but want the water chemistry handled by a CPO-certified pro.",
        "items": [
            "Weekly water test & chemical balancing",
            "Skimmer & pump baskets emptied",
            "Quick look at pump, filter & equipment",
            "Door-hanger visit report every week",
        ],
    },
    {
        "slug": "full-service",
        "why": "You want a clean, balanced pool every week without doing the work. Full Service covers skimming, brushing, vacuuming, chemistry and equipment checks.",
        "name": "Full Service",
        "tag": "Most popular",
        "featured": True,
        "for": "You want to walk outside and find a clean, balanced pool every week, without lifting a brush.",
        "items": [
            "Everything in Balance, plus:",
            "Surface skimming",
            "Brushing walls, steps & tile line",
            "Vacuuming the floor",
            "Equipment check & small adjustments",
            "Priority scheduling for repairs",
        ],
    },
    {
        "slug": "full-service-plus",
        "why": "Your salt cell or cartridge filter needs scheduled cleaning to last. Full Service Plus builds that preventive work in, along with discounted openings and closings.",
        "name": "Full Service Plus",
        "tag": "Salt & cartridge pools",
        "for": "You have a saltwater system or cartridge filter and want the preventive work built in, not billed later.",
        "items": [
            "Everything in Full Service, plus:",
            "Salt cell cleaning twice a year",
            "Winter dummy-cell swap to protect your cell",
            "Cartridge filter cleaning every 90 days",
            "Discounted seasonal opening & closing",
        ],
    },
]

# ---------------------------------------------------------------- SERVICES
# Slugs match the CURRENT live site so existing rankings and links carry over.
SERVICES = [
    {
        "slug": "weekly-pool-maintenance",
        "name": "Weekly Pool Maintenance",
        "short": "Chemistry, cleaning and equipment checks on the same day every week.",
        "icon": "calendar",
        "title": "Weekly Pool Maintenance in Lexington, SC",
        "meta": "Weekly pool cleaning and chemical balancing in Lexington & Richland County, SC. CPO-certified, flat monthly rate, a visit report after every service.",
        "h1": "Weekly Pool Maintenance in Lexington & Richland County",
        "lead": "Same route day, same checklist, every week. We balance the water, clean the pool and check your equipment. Before we leave, you get a door hanger showing exactly what we did.",
        "included_title": "What happens on every weekly visit",
        "included": [
            ("Test & balance", "Chlorine, pH, alkalinity and stabilizer tested on site and adjusted to the right range for the season."),
            ("Skim & empty baskets", "Leaves, pollen and bugs off the surface; skimmer and pump baskets emptied."),
            ("Brush & vacuum", "Walls, steps and tile line brushed so algae can't get a foothold; floor vacuumed."),
            ("Equipment check", "Pump pressure, filter, heater and salt system looked over so small issues get caught early."),
            ("Deck & water level", "Deck blown off and water level checked. If your pool needs water, the door hanger tells you how many inches to add."),
            ("Door hanger", "Every service checked off on our door hanger, with service comments and the date of your next service, so you never have to wonder if we came."),
        ],
        "photos_title": "The door hanger you'll find after every visit",
        "photos": [{"file": "photos/palmetto-pool-door-hanger.jpg", "alt": "Palmetto Pool Solutions door hanger. Front: checklist of services performed, from water tested and baskets cleaned to pool brushed, vacuumed and chemically balanced. Back: service comments, water to add, date and time, and date of next service.",
                    "w": 896, "h": 1200, "contain": True, "caption": "Our actual door hanger: services checked off on the front, comments and your next service date on the back."}],
        "signs_title": "Weekly service is a good fit if…",
        "signs": [
            "You'd rather spend weekends in the pool than working on it",
            "Your last pool company stopped showing up or calling back",
            "Pollen, pine straw or oak leaves bury your pool every spring",
            "You travel and need the pool handled while you're gone",
        ],
        "faqs": [
            ("How much does weekly pool service cost in Lexington?", "It depends on your pool's size, type (in-ground, above-ground, salt or chlorine), tree cover and equipment. After a free evaluation we quote one flat monthly rate, with no teaser pricing that jumps after month one."),
            ("Do I need to be home for weekly service?", "No. Most customers aren't. We just need gate access and any pets kept inside on your service day. The door hanger tells you what was done."),
            ("Do you service above-ground pools?", "Yes. We care for above-ground pools as well as in-ground pools, including ones other companies turned down."),
        ],
    },
    {
        "slug": "green-to-clean-pool-recovery",
        "name": "Green to Clean Recovery",
        "short": "Algae recovery without draining, for pools that got away from you.",
        "icon": "leaf",
        "title": "Green Pool Cleaning & Algae Removal, Lexington SC",
        "meta": "Green pool? We clear algae without draining your pool in Lexington, Columbia and the Midlands. Most pools recover in 1–7 days. Free evaluation.",
        "h1": "Green Pool Recovery in Lexington & Columbia: No Draining Required",
        "lead": "A green pool is fixable, usually without draining a drop. We kill the algae, clear the water and get your filtration working, then set you up so it doesn't happen again.",
        "included_title": "How we turn a green pool blue",
        "included": [
            ("Assess", "We test the water and check the pump and filter. Most green pools have an equipment problem behind them."),
            ("Shock & treat", "A targeted chemical treatment matched to how heavy the algae is."),
            ("Brush, vacuum & filter", "Dead algae gets brushed loose, vacuumed out and filtered until the water clears."),
            ("Rebalance", "Once it's clear we bring the water back into balance so it stays that way."),
        ],
        "signs_title": "Typical timelines",
        "signs": [
            "Light green or cloudy: about 1–2 days",
            "Medium green, floor not visible: about 2–4 days",
            "Dark green or black \"swamp\": a week or more",
            "Every recovery ends with a plan to keep it from coming back",
        ],
        "faqs": [
            ("Do you have to drain my pool to fix green water?", "Almost never. We recover pools chemically and mechanically. Draining is rarely needed and can risk damage to liners and plaster."),
            ("Why did my pool turn green?", "Usually low chlorine, a filter or pump problem, heavy rain diluting the water, or phosphates from pollen and debris feeding algae. We'll tell you which one it was."),
        ],
    },
    {
        "slug": "specialized-pool-cleaning",
        "name": "Salt Cell & Filter Cleaning",
        "short": "Preventive salt cell and cartridge filter cleaning that extends equipment life.",
        "icon": "sparkle",
        "title": "Salt Cell & Filter Cleaning in Lexington, SC",
        "meta": "Professional salt cell cleaning, winter dummy-cell swaps and cartridge filter cleaning in Lexington & Richland County, SC.",
        "h1": "Salt Cell & Cartridge Filter Cleaning",
        "lead": "Scaled-up salt cells and clogged cartridges are the quiet reason pools go cloudy and equipment wears out early. Cleaning them on a schedule costs far less than replacing them.",
        "included_title": "What we clean and how often",
        "included": [
            ("Salt cell cleaning", "Twice a year, we descale your cell so it keeps making chlorine efficiently."),
            ("Winter dummy cell", "In cold months we swap in a dummy cell to protect your real one when it can't produce anyway."),
            ("Cartridge filter cleaning", "Every 90 days, cartridges are pulled, deep-cleaned and inspected for tears."),
            ("Condition report", "We let you know when a cell or cartridge is near the end of its life, before it fails."),
        ],
        "signs_title": "Signs your cell or filter needs attention",
        "signs": [
            "Salt system shows a \"check cell\" or low-output warning",
            "Filter pressure is 8–10 PSI above its clean reading",
            "Water stays cloudy even with good chemistry",
            "You can't remember the last time it was cleaned",
        ],
        "faqs": [
            ("Can you clean my salt cell on a schedule?", "Yes. We can add scheduled salt cell and cartridge filter cleaning to your weekly service, or do it as a one-time visit."),
        ],
    },
    {
        "slug": "pool-pump-filter-repair",
        "name": "Pump & Filter Repair",
        "short": "Honest diagnosis, then repairs or replacement done right.",
        "icon": "wrench",
        "title": "Pool Pump & Filter Repair in Lexington, SC",
        "meta": "Pool pump not running? Filter leaking or losing pressure? Fast, honest pump and filter diagnosis and repair in Lexington & Columbia, SC.",
        "h1": "Pool Pump & Filter Repair in Lexington & Columbia",
        "lead": "When the pump quits, the clock starts on a green pool. We diagnose the real problem, explain your options in plain English, and quote it before we start.",
        "included_title": "What we fix",
        "included": [
            ("Pumps", "Won't prime, loud bearings, leaking seals, motor won't start or trips the breaker."),
            ("Filters", "Cartridge, sand and DE filters: leaks, high pressure, broken laterals or grids."),
            ("Plumbing at the pad", "Valves, unions and small leaks around your equipment."),
            ("Replace vs. repair", "If replacing makes more sense, we'll show you why, and what it saves."),
        ],
        "signs_title": "Call us if you notice",
        "signs": [
            "Screeching, grinding or humming from the pump",
            "Water leaking around the pump or filter",
            "Pressure gauge reading much higher or lower than normal",
            "Air bubbles blowing out of the return jets",
        ],
        "faqs": [
            ("Do I have to be a weekly customer to get a repair?", "No, but weekly customers get priority scheduling. Most pump and filter problems we see on routes get caught before they turn into emergencies."),
        ],
    },
    {
        "slug": "pool-equipment-upgrades",
        "name": "Equipment Upgrades",
        "short": "Variable-speed pumps, saltwater conversions and energy-saving upgrades.",
        "icon": "bolt",
        "title": "Variable-Speed Pumps & Salt Conversions, Lexington SC",
        "meta": "Lower your pool's power bill with a variable-speed pump, or convert to saltwater. Pool equipment upgrades in Lexington & Richland County, SC.",
        "h1": "Pool Equipment Upgrades: Variable-Speed Pumps & Salt Conversions",
        "lead": "An old single-speed pump can be one of the biggest power draws at your house. A variable-speed pump can save roughly $300–$800 or more a year. A saltwater conversion means far fewer chlorine runs.",
        "included_title": "Upgrades we install",
        "included": [
            ("Variable-speed pumps", "Run slower and longer for the same filtration at a fraction of the power."),
            ("Saltwater conversions", "Your pool makes its own chlorine; softer-feeling water and fewer jugs to haul."),
            ("Energy-efficient equipment", "Right-sized filters and automation that match how you actually use the pool."),
            ("Straight-talk recommendations", "If an upgrade won't pay off for your pool, we'll say so."),
        ],
        "signs_title": "Worth considering if…",
        "signs": [
            "Your pump is single-speed and more than a few years old",
            "Your summer power bill jumps when the pool opens",
            "You're tired of buying and storing chlorine",
            "Your equipment is failing anyway and needs replacement",
        ],
        "faqs": [
            ("How much can a variable-speed pump save?", "It depends on your current pump, run time and power rates. Many pool owners save roughly $300–$800 or more a year. We'll estimate it for your setup during the evaluation."),
        ],
    },
    {
        # Added Dec 18, 2026: Mike confirmed he does commercial pool cleaning. See the "Needs client approval" list in the PR before launch.
        "slug": "commercial-pool-cleaning",
        "name": "Commercial Pool Cleaning",
        "offer_name": "commercial pool service",
        "short": "Cleaning, water chemistry and equipment care for HOA, apartment and community pools.",
        "icon": "users",
        "title": "Commercial Pool Cleaning & Service in Lexington, SC",
        "meta": "Commercial pool cleaning for HOA, apartment and community pools in Lexington & Columbia, SC. CPO certified, licensed and insured. Free evaluation.",
        "h1": "Commercial Pool Cleaning & Maintenance in Lexington & Columbia",
        "lead": "HOA, neighborhood and apartment pools see more swimmers, bigger chemistry swings and more rules than a backyard pool. We keep them clean, balanced and running, and we answer the phone when your board or residents need us.",
        "intro_html": "<p>Palmetto Pool Solutions is a family-owned, CPO-certified pool company based in Lexington, SC. The same team that handles <a href=\"/services/weekly-pool-maintenance/\">weekly pool maintenance</a> for homeowners across Lexington and Richland counties also cleans and maintains commercial pools: HOA and neighborhood pools, apartment and condo community pools, and other shared pools.</p><p>When something breaks, you don't need a second company. We handle <a href=\"/services/pool-pump-filter-repair/\">pump and filter repair</a>, <a href=\"/services/green-to-clean-pool-recovery/\">green pool recovery</a> and <a href=\"/services/specialized-pool-cleaning/\">salt cell and cartridge filter cleaning</a> too.</p>",
        "included_title": "What our commercial pool service covers",
        "included": [
            ("Water testing & balancing", "Chlorine, pH, alkalinity and stabilizer tested on site and adjusted. Heavy swimmer loads and Midlands heat burn through chlorine fast, so we stay ahead of it."),
            ("Skimming, brushing & vacuuming", "Leaves, pollen and debris off the surface, walls and tile line brushed, floor vacuumed, and skimmer and pump baskets emptied."),
            ("Equipment checks", "Pumps, filters, heaters and salt systems looked over on every visit, so small problems get caught before they close the pool."),
            ("A visit report every time", "A door-hanger visit report after every service, so your manager or board knows the pool was serviced."),
            ("Repairs from the same team", "Pump and filter repairs, plumbing at the pad and equipment upgrades, explained in plain English and quoted before we start."),
            ("Opening & closing", "Pool opening before your swim season starts, and closing or winter care after it ends, timed for the Midlands' long season."),
        ],
        "signs_title": "Commercial pool service is a good fit if…",
        "signs": [
            "Your board or management company is tired of chasing a pool vendor who doesn't call back",
            "Residents are complaining about cloudy or green water",
            "Summer crowds and July heat keep knocking your chemistry out of range",
            "Your pump and filter are getting old and nobody is keeping an eye on them",
        ],
        "sections": [
            ("South Carolina rules for HOA and apartment pools",
             "<p>In South Carolina, any pool that isn't built for a single-family home or duplex counts as a public pool under SCDES Regulation 61-51. That includes pools at apartments, condominiums, hotels, country clubs and subdivisions. A few of the rules that shape how these pools are run:</p>"
             "<ul><li>The pool has to be run under an operator who holds a valid South Carolina pool operator certification, and the operator of record must inspect it at least three times a week while it's open.</li>"
             "<li>Chlorine (or bromine) and pH are tested poolside and recorded every day the pool is open. Stabilizer is checked weekly if the pool uses it.</li>"
             "<li>Readings go in a bound log book with numbered pages, initialed, kept for 18 months and available to inspectors.</li>"
             "<li>Free chlorine has to stay between 1 and 8 ppm, and pH between 7.0 and 7.8.</li></ul>"
             "<p>We'll go over what your pool needs during your free evaluation. You can read the full rules on the <a href=\"https://www.des.sc.gov/programs/bureau-water/recreational-waters/water-regulations-standards-public-swimming-pools\" rel=\"noopener\">SCDES public swimming pool page</a>.</p>"),
        ],
        "why_title": "Why community pools choose a local, family-owned company",
        "why": [
            ("We answer our phone", "Call or text and we pick up. If we miss you, expect a callback within the hour during business hours."),
            ("CPO certified, licensed & insured", "Owner Mike Brazell is a Certified Pool Operator, and Palmetto Pool Solutions is licensed and fully insured."),
            ("No call center", "No 1-800 number. You talk to a Lexington County family business that knows Midlands pools season by season."),
            ("Straight answers", "If something needs repair or replacement, we tell you why and quote it first. Resurfacing goes to specialists we trust, and we tell you that up front."),
        ],
        "faq_title": "Commercial pool service questions",
        "faqs": [
            ("Do you service HOA and neighborhood pools?", "Yes. We clean and maintain HOA, neighborhood, apartment and condo pools across Lexington County and nearby Richland County, including Lexington, Irmo, Chapin, West Columbia and Columbia."),
            ("Is an HOA pool a public pool in South Carolina?", "Yes. Under SCDES Regulation 61-51, any pool not built for a single-family home or duplex is a public pool, and subdivision pools are named in the rules. Public pools need a certified operator, daily chlorine and pH readings and a bound log book."),
            ("How much does commercial pool service cost?", "It depends on the pool's size, how many swimmers it sees, its equipment and how often it needs service. We start with a free evaluation, then quote it. No teaser pricing."),
            ("Can you clear a green community pool before opening day?", "Usually, yes. Our Green to Clean recovery clears algae without draining in most cases. Most pools recover in 1 to 7 days, depending on how green they are."),
            ("Do you resurface commercial pools?", "No. We don't do resurfacing ourselves. We'll assess the surface and refer you to a resurfacing specialist we trust."),
        ],
        "related_title": "More ways we help community pools",
        "related": [
            ("pool-pump-filter-repair", "Pumps, filters and plumbing at the pad, diagnosed and quoted before we start."),
            ("green-to-clean-pool-recovery", "Algae recovery without draining, for pools that got away from you."),
            ("specialized-pool-cleaning", "Scheduled salt cell and cartridge filter cleaning that extends equipment life."),
            ("pool-equipment-upgrades", "Variable-speed pumps and energy-saving equipment for pools that run all day."),
        ],
        "cta_title": "Get a free commercial pool evaluation",
        "cta_text": "Call or text Mike's team. We'll look at your pool and equipment, talk through what your pool needs to stay in line with state rules, and give you a straight quote.",
    },
    {
        "slug": "pool-liner-repair",
        "name": "Liner Repair & Replacement",
        "short": "Honest assessment, then the right specialist for the job.",
        "icon": "search",
        "title": "Pool Liner Repair & Replacement in Lexington, SC",
        "meta": "Torn, faded or leaking vinyl pool liner? We assess it honestly and connect you with trusted liner specialists in the Midlands.",
        "h1": "Pool Liner Repair & Replacement",
        "lead": "Liners are specialty work, so we don't pretend otherwise. We assess the damage, tell you whether it's a patch or a replacement, and connect you with a liner specialist we trust.",
        "included_title": "How it works",
        "included": [
            ("Assessment", "We check for tears, wrinkles, fading and leaks during a visit."),
            ("Patch when possible", "Small tears and punctures can often be patched, even underwater."),
            ("Specialist referral", "For replacements, we refer you to a specialist we'd use on our own pool."),
            ("Water care after", "New liners need careful chemistry early on. We handle that part."),
        ],
        "signs_title": "Signs of a liner problem",
        "signs": [
            "Water level dropping faster than evaporation",
            "Wrinkles, bulges or liner pulling from the track",
            "Faded, brittle or stained vinyl",
            "Visible tears or punctures",
        ],
        "faqs": [],
    },
    {
        "slug": "pool-surface-gunite-repair",
        "name": "Surface & Gunite Repair",
        "short": "Plaster and gunite assessment with trusted resurfacing referrals.",
        "icon": "layers",
        "title": "Pool Surface & Gunite Repair in Lexington, SC",
        "meta": "Rough, stained or cracking pool plaster? We assess pool surfaces and connect you with trusted resurfacing specialists in Lexington & Columbia, SC.",
        "h1": "Pool Surface & Gunite Repair",
        "lead": "Rough plaster, stains and cracks often start with water chemistry. We figure out the cause, protect the surface you have, and bring in a resurfacing specialist when it's time.",
        "included_title": "How we help",
        "included": [
            ("Surface assessment", "Stains, etching, roughness and cracks identified and explained."),
            ("Chemistry that protects", "Balanced water slows etching and scaling on plaster and gunite."),
            ("Resurfacing referral", "When it's time, we connect you with specialists we trust."),
            ("Start-up care", "Fresh plaster needs careful start-up chemistry. We can handle it."),
        ],
        "signs_title": "Signs your surface needs attention",
        "signs": [
            "Rough spots that snag swimsuits or scrape feet",
            "Brown, green or chalky stains that won't brush off",
            "Visible cracks or hollow-sounding areas",
            "Plaster that's more than 10–15 years old",
        ],
        "faqs": [],
    },
]

# ---------------------------------------------------------------- AREAS
# Existing slugs kept: lexington, columbia, irmo, chapin, west-columbia.
# New pages added: cayce, forest-acres, blythewood.
AREAS = [
    {
        "slug": "pool-service-lexington-sc", "city": "Lexington", "county": "Lexington County",
        "zips": "29072, 29073", "existing": True,
        "intro": "Lexington is home. We grew up here, our routes start here, and most of our customers are a short drive from the Town Center. If you're anywhere from Red Bank to Lake Murray's south shore, we're probably already in your neighborhood each week.",
        "local": [
            ("Spring pollen is relentless", "Pine and oak pollen coat Lexington pools every March and April. It feeds algae and clogs filters, so we brush and clean filters more often during pollen season."),
            ("Summer storms dilute your water", "Afternoon thunderstorms can drop inches of rain in an hour. We rebalance after heavy rain so a storm doesn't turn into a green pool."),
            ("Long swim season", "Lexington pools are often swimmable from May into October, so consistent weekly care matters more than in places with short summers."),
        ],
        "faqs": [
            ("Do you offer weekly pool service in Lexington, SC?", "Yes. Lexington is our home base, with weekly routes throughout 29072 and 29073. Call or text (803) 394-0765 for a free evaluation."),
        ],
    },
    {
        "slug": "pool-service-gilbert-sc", "city": "Gilbert", "county": "Lexington County",
        "zips": "29054", "existing": False,
        "intro": "Gilbert is peach country, home of the Lexington County Peach Festival every Fourth of July, and a short drive west of Lexington. Plenty of Gilbert pools sit on bigger, wooded or rural lots, and they're on our weekly Lexington County routes just like pools in town.",
        "local": [
            ("Bigger lots, more debris", "Wooded and rural lots mean pine straw, leaves and heavy spring pollen. Weekly skimming, basket cleaning and brushing keep it from feeding algae."),
            ("Topping off from a well?", "Well water can carry iron and other metals that stain plaster and tint the water. Tell us at your evaluation and we'll test for it before it becomes a stain."),
            ("Same service as in town", "Gilbert customers get the same route day, flat monthly rate and door hanger after every visit as our Lexington customers."),
        ],
        "faqs": [
            ("Do you offer pool service in Gilbert, SC?", "Yes. Gilbert (29054) is part of our Lexington County service area, with weekly routes, green-to-clean recovery and pump and filter repair."),
        ],
    },
    {
        "slug": "pool-service-batesburg-leesville-sc", "city": "Batesburg-Leesville", "county": "Lexington County",
        "zips": "29006, 29070", "existing": False,
        "intro": "Batesburg-Leesville sits at the western edge of Lexington County, a long way from most pool companies' routes. It isn't too far for us: we're a Lexington County family business, and the whole county is our service area.",
        "local": [
            ("Weekly service out west", "The same weekly checklist, flat monthly rate and door hanger our customers in Lexington get, without having to beg someone to drive out."),
            ("Well water and older equipment", "Many homes here fill from a well, and many pools have seen a lot of seasons. We test for metals and keep an eye on aging pumps and filters on every visit."),
            ("Green pool? No draining", "Pools that sat unused come back with our Green to Clean recovery, usually without draining a drop."),
        ],
        "faqs": [
            ("Do you service pools in Batesburg-Leesville?", "Yes. Batesburg-Leesville (29006 and 29070) is part of our Lexington County service area. Call or text (803) 394-0765 to get on a route."),
        ],
    },
    {
        "slug": "pool-service-columbia-sc", "city": "Columbia", "county": "Richland County",
        "zips": "29201–29229", "existing": True,
        "intro": "Columbia didn't get the nickname \"Famously Hot\" by accident. Long, steamy summers burn through chlorine fast, and many pools in established neighborhoods like Shandon, Rosewood and Northeast Columbia run on equipment that's seen a lot of seasons.",
        "local": [
            ("Heat burns off chlorine", "When water temperatures climb into the upper 80s, chlorine demand jumps. Weekly testing keeps you ahead of the algae that loves warm water."),
            ("Older equipment, older pools", "Many in-town pools have aging pumps and filters. Our weekly equipment check catches leaks and failing motors before they strand you mid-July."),
            ("Mature trees", "Leafy neighborhoods mean full skimmer baskets and more brushing, which our weekly visit covers."),
        ],
        "faqs": [
            ("Do you service pools inside Columbia city limits?", "Yes. We service Columbia and the surrounding Richland County communities, including Forest Acres and Northeast Columbia."),
        ],
    },
    {
        "slug": "pool-service-irmo-sc", "city": "Irmo", "county": "Lexington & Richland Counties",
        "zips": "29063", "existing": True,
        "intro": "Irmo sits right where Lexington and Richland counties meet, between Lake Murray and the Harbison area. We run routes through Irmo every week and serve pools on both sides of the county line.",
        "local": [
            ("Two counties, one route", "Whether your address says Lexington or Richland County, we come out on the same weekly schedule."),
            ("Lake-area debris", "Homes near the lake and wooded lots see heavy leaf and pollen loads. We plan our brushing and filter cleaning around them."),
            ("Busy family pools", "Lots of Irmo pools see heavy summer use, which means higher chlorine demand. Weekly balancing keeps the water comfortable and safe."),
        ],
        "faqs": [
            ("Is Irmo in your service area?", "Yes. Irmo (29063) is on our weekly routes, including neighborhoods toward Lake Murray and Harbison."),
        ],
    },
    {
        "slug": "pool-service-chapin-sc", "city": "Chapin", "county": "Lexington County",
        "zips": "29036", "existing": True,
        "intro": "They call Chapin the Capital of Lake Murray, and plenty of Chapin pools belong to lake homes and weekend places. These pools need care whether or not anyone's there to see them.",
        "local": [
            ("Second homes and lake houses", "If you're only at the lake some weekends, weekly service means the pool is clean when you arrive, not green."),
            ("Openings & closings", "Seasonal opening and closing service, discounted for weekly customers."),
            ("Wooded lots", "Pines and hardwoods around Chapin homes mean pollen in spring and leaves in fall. We plan for both."),
        ],
        "faqs": [
            ("Can you service my Chapin lake house pool while I'm away?", "Yes. Many of our Chapin customers aren't home on service day. Your door hanger and our follow-up let you know everything's handled."),
        ],
    },
    {
        "slug": "pool-service-west-columbia-sc", "city": "West Columbia", "county": "Lexington County",
        "zips": "29169, 29170, 29172", "existing": True,
        "intro": "From neighborhoods near the Congaree River to newer subdivisions out toward Lexington, West Columbia has every kind of pool: older plaster, vinyl, above-ground and brand-new salt systems. We service them all.",
        "local": [
            ("Every pool type", "In-ground, above-ground, plaster, vinyl, salt or chlorine. Our technicians are CPO certified and work on all of them."),
            ("Older pools that need a reset", "Neglected or long-unused pools are common here. Our Green to Clean recovery brings them back without draining."),
            ("Quick to reach", "West Columbia is minutes from our Lexington base, which makes repair calls fast."),
        ],
        "faqs": [
            ("Do you serve all of West Columbia?", "Yes. We cover 29169, 29170 and 29172, including Springdale and the areas along the river."),
        ],
    },
    {
        "slug": "pool-service-cayce-sc", "city": "Cayce", "county": "Lexington County",
        "zips": "29033", "existing": False,
        "intro": "Cayce homeowners get the same weekly routes, flat monthly pricing and door-hanger visit reports as our Lexington customers. We're just across the river from Columbia and a few minutes from home base.",
        "local": [
            ("Established neighborhoods", "Many Cayce pools have been around for decades. Our equipment checks help squeeze more life out of older pumps and filters."),
            ("River-valley humidity", "Hot, humid summers near the Congaree push chlorine demand up. Weekly balancing keeps up with it."),
            ("Straight answers on repairs", "If something's failing, we'll tell you plainly whether to repair or replace."),
        ],
        "faqs": [
            ("Do you offer pool service in Cayce, SC?", "Yes. Cayce (29033) is part of our Lexington County service area with weekly routes."),
        ],
    },
    {
        "slug": "pool-service-forest-acres-sc", "city": "Forest Acres", "county": "Richland County",
        "zips": "29206", "existing": False,
        "intro": "Forest Acres lives up to its name: big, mature trees over nearly every backyard. That shade is beautiful, but it fills pools with leaves, pollen and organic debris that pool owners fight all year.",
        "local": [
            ("Heavy leaf load", "Thorough skimming, basket cleaning and brushing are part of every weekly visit."),
            ("Phosphates from debris", "Decaying leaves feed algae. We watch for it and treat it before the pool turns."),
            ("Filters work harder", "Shaded, leafy pools clog filters faster. We can schedule cartridge cleaning every 90 days as part of your weekly service."),
        ],
        "faqs": [
            ("Do you service pools in Forest Acres?", "Yes. Forest Acres (29206) is part of our Richland County service area."),
        ],
    },
    {
        "slug": "pool-service-blythewood-sc", "city": "Blythewood", "county": "Richland County",
        "zips": "29016", "existing": False,
        "intro": "Blythewood keeps growing, and so does the number of new pools in its subdivisions. Many are saltwater systems that need the right care from day one to protect the equipment you just paid for.",
        "local": [
            ("New pool start-ups", "Fresh plaster and new equipment need careful chemistry in the first weeks. We handle start-up balancing."),
            ("Salt systems", "We clean salt cells twice a year and swap in a dummy cell for winter, so your cell lasts."),
            ("Set it and forget it", "Busy families get a flat monthly rate and a visit report every week, with nothing to manage."),
        ],
        "faqs": [
            ("Is Blythewood in your service area?", "Yes. We serve Blythewood (29016) and northeast Richland County. Call or text to confirm your route day."),
        ],
    },
]

# Real reviews from the current site (palmettopoolsolutions.com home and /about), full text.
# All three are Lexington customers. Add Columbia / Irmo / Chapin reviews as Mike collects them (never invent).
REVIEWS = [
    ("Jenn S.", "Lexington, SC", "This has to be the friendliest and best pool service out there. I called several places that wouldn't even service my above ground pool. When I called Mike, he said no problem. My pool has been crystal clear and clean all summer long. In this day and age you can't be too careful who you trust to do service at your house. Mike and his crew have gone above and beyond as far as kind, impeccable quality service. As long as I own my pool, Palmetto Pool Solutions are the only people I will use for my pool!"),
    ("Sherri O.", "Lexington, SC", "Great service and transparency! Mike gave me a quote, showed up on time and communicated with me through the process of replacing our pool pump! Great experience and great guy. Folks that serve with integrity are hard to find sometimes. I will use Mike and Palmetto Pool Solutions again!"),
    ("Traci W.", "Lexington, SC", "OMG Mike is wonderful!! I called him about our pool and even though he was swamped he found a way to fit us in. His communication was amazing and he made sure to follow up to make sure all was good. I strongly recommend him for any pool concerns you might have!!"),
]

GENERAL_FAQS = [
    ("How much does pool service cost?", "Every pool is different: size, type, tree cover and equipment all matter. After a free evaluation we give you one flat monthly rate. No teaser pricing, no surprise fees."),
    ("Do I need to be home on service day?", "No. We just need gate access and pets secured. You'll find a door hanger checking off everything we did, with any comments and your next service date."),
    ("Are you certified and insured?", "Yes. We're CPO certified (Certified Pool Operator), licensed and fully insured."),
    ("What if I call and you don't answer?", "We answer our phone. If you do hit voicemail, expect a callback within the hour during business hours."),
    ("Do you service above-ground and saltwater pools?", "Yes. In-ground, above-ground, saltwater and chlorine pools are all on our routes."),
]

CALENDAR = [
    ("January–February", "Winter watch", ["Keep the pump running on freezing nights to protect plumbing", "Swap in a dummy salt cell; real cells can't produce in cold water", "Check water level and chemistry every couple of weeks", "Good time to schedule equipment upgrades before the spring rush"]),
    ("March–April", "Pollen season", ["Yellow pine pollen coats everything, so brush and skim often", "Clean filters more frequently; pollen clogs them fast", "Watch phosphates; pollen feeds early-season algae", "Open covered pools before water warms and algae starts"]),
    ("May", "Ramp-up", ["Water temperatures climb, and so does chlorine demand", "Check stabilizer (CYA) levels before peak sun", "Clean the salt cell before summer", "Confirm the pump run time for longer days"]),
    ("June–August", "Peak heat & storms", ["Test and balance weekly at minimum; heat burns off chlorine", "Rebalance after heavy thunderstorms dilute the water", "Run the pump longer; circulation fights algae", "Watch for pump strain on the hottest days"]),
    ("September–October", "Still swimming", ["Midlands pools often stay swimmable into October", "Leaf drop begins, so skimmer baskets fill faster", "Clean the cartridge filter after summer", "Decide on winter care vs. closing"]),
    ("November–December", "Wind-down", ["Close the pool or switch to winter maintenance", "Keep leaves off covers and out of the water", "Protect equipment from the first freezes", "Schedule repairs during the slow season"]),
]


# Logo: the real logo (assets/logo.png is a white knockout cut from Mike's JPG, so it sits on any navy).


PLANS_FAQS = GENERAL_FAQS[:3] + [
    ("Are chemicals included in the monthly rate?", "Your evaluation quote spells out exactly what's included, so there are no surprise chemical charges on your bill."),
    ("Can I switch plans later?", "Yes. If your needs change, like adding a salt system or wanting us to take over the cleaning, just call or text and we'll move you to the plan that fits."),
    ("Do you offer service year-round?", "Yes. Midlands pools are often swimmable from May into October, and we offer winter care as well as seasonal openings and closings."),
]

CONFIG = {
  "business": {
    "name": "Palmetto Pool Solutions", "legal_name": "Palmetto Pool Solutions, LLC",
    "domain": "https://palmettopoolsolutions.com",
    "phone": "(803) 394-0765", "tel": "+18033940765", "email": "palmettopoolsolutions@gmail.com",
    "schema_type": ["LocalBusiness", "HomeAndConstructionBusiness"],
    "description": "Family-owned in Lexington County, SC. CPO-certified weekly pool service, green pool recovery, pump and filter repair and equipment upgrades for homeowners in Lexington and Richland counties.",
    "address": {"locality": "Lexington", "region": "SC"},   # service-area business: no street (the street is only in the Terms contact block)
    "geo": (33.9815, -81.2362),
    "hours": [(["Monday","Tuesday","Wednesday","Thursday","Friday"], "08:00", "17:00")],
    "hours_text": "Mon–Fri 8:00 AM – 5:00 PM",
    "counties": ["Lexington County, SC", "Richland County, SC"],
    "founder": "Mike Brazell",
    "knows_about": ["Pool maintenance", "Pool water chemistry", "Salt chlorine generators", "Green pool recovery", "Variable-speed pool pumps", "Commercial pool maintenance"],
    "social": {"facebook": "https://www.facebook.com/palmettopoolsolutionsllc", "instagram": "https://www.instagram.com/palmettopoolsolutions/"},
  },
  "theme": {
    # primary = the navy sampled from Mike's own logo (#1b227d), so the header and logo read as one piece.
    "colors": {"primary": "#1b227d", "primary_deep": "#11165a", "secondary": "#27b3c2", "secondary_deep": "#0f7f8c",
               "secondary_wash": "#e3f6f8", "accent": "#f3b53f", "accent_text": "#11165a", "surface": "#f7f2e9"},
    "fonts": {"display": "oswald", "body": "inter"},   # Oswald echoes the condensed capitals of his logo
    "radius": "soft", "heading_case": "none", "divider": "wave", "texture": "ripples", "hero_layout": "card",
  },
  "logo": {"type": "image", "file": "logo.png", "width": 114, "height": 60, "schema_file": "logo-schema.jpg"},
  "favicon_svg": '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 32 32"><clipPath id="r"><rect width="32" height="32" rx="7"/></clipPath><image clip-path="url(#r)" width="32" height="32" href="data:image/png;base64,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"/></svg>',   # Mike's full logo (hi-res file he sent, Dec 18) centered on his navy
  "og_image": "og-image.jpg",        # real photo of Mike with the company banner, 1200x630
  "integrations": {
    "form_mode": "web3forms",
    "web3forms_access_key": "e088f1a2-f364-4726-a392-3e348ce9e112",   # created with palmettopoolsolutions@gmail.com (public by design)
    "web3forms_subject": "New pool evaluation request from palmettopoolsolutions.com",
    "web3forms_from_name": "Palmetto Pool Solutions website",
    "thank_you_slug": "thank-you",
    "gtm_id": "GTM-K3752MP5",          # Mike's OWN Tag Manager account; GA4 + generate_lead tags live inside it
    "google_review_write_url": "https://g.page/r/CSSJuhDXidrPEBM/review",   # Mike's GBP review link: "★★★★★ Leave us a Google review" button + footer link
  },
  "launched": True,                  # approved by Mike Nov 27, 2026 (without plans): launch blockers now STOP the build
  "labels": {
    "cta": "Free Pool Evaluation", "cta_short": "Free Evaluation", "cta_long": "Get a Free Pool Evaluation",
    "phone_prefix": "Call or text", "topbar_promise": "Family-owned in Lexington County. We answer our phone, and missed calls get a callback within the hour.",
    "footer_blurb": "Family-owned in Lexington County, SC. CPO-certified pool care for homeowners across Lexington & Richland counties. Licensed and fully insured.",
    "footer_services_title": "Services",
    "reviews_title": "What our Lexington County neighbors are saying",
    "cta_band_title": "Ready to stop thinking about your pool?",
    "cta_band_text": "Call or text Mike's team, and we'll set up a free pool evaluation. You'll get an honest look at your pool and one flat monthly number.",
    "aside_title": "Get a free pool evaluation", "aside_text": "We answer our phone. If we miss you, we call back within the hour.",
    "aside_badges": "✓ Family-owned in Lexington County · ✓ CPO certified · ✓ Licensed & insured",
  },
  "home": {
    "title": "Weekly Pool Service & Maintenance in Lexington, SC",
    "meta": "Family-owned weekly pool service in Lexington & Richland counties, SC. CPO certified, flat monthly rate, visit report every week. (803) 394-0765",
    "eyebrow": "Family-owned in Lexington County, SC",
    "h1": "Weekly pool service for Lexington homeowners who are <em>done</em> chasing their pool company",
    "lead": "Lifelong Lexington County locals caring for pools across Lexington and Richland counties. One flat monthly rate, the same route day every week, and a visit report on your door after every service.",
    "secondary_cta": ("See Weekly Service", "services/weekly-pool-maintenance"),
    "proof": ["Serving Lexington & Richland counties", "Above-ground & in-ground", "Salt & chlorine pools"],
    "hero_owner": {"photo": "photos/mike-brazell-avatar.jpg", "alt": "Mike Brazell, owner of Palmetto Pool Solutions",
                   "name": "Mike Brazell, owner", "text": "CPO certified · Lifelong Lexington County resident"},
    # Mirrors Mike's real door hanger (assets/photos/palmetto-pool-door-hanger.jpg): checklist front, comments + next service on the back.
    "hero_card": {"label": "Door hanger", "title": "We performed the following services on your pool", "sub": "Left on your door after every visit", "badge": "Example", "hanger": True,
                  "checks": ["Water tested", "Water level", "Baskets cleaned", "Deck blown off", "Equipment checked", "Filter cleaned", "Brushed & vacuumed", "Water balanced"],
                  "note": "Service comments: \"Pine pollen heavy this week, cleaned the filter.\" Date of next service: next Tuesday.",
                  "link": ("See our actual door hanger", "services/weekly-pool-maintenance", "#photos")},   # hero_card.link: (label, slug, optional #anchor)
    "trust": [("home", "Family-Owned", "Lexington County, SC"), ("badge", "CPO Certified", "Certified Pool Operator"),
              ("shield", "Licensed & Insured", "Fully covered, every visit"), ("phone", "We Answer", "Callback within the hour")],
    # Mike's own words, from the current /about page.
    "owner": {"eyebrow": "Meet the owner", "title": "Hi, I'm Mike Brazell.",
              "photo": {"file": "photos/mike-brazell-owner-lexington-parade.jpg", "alt": "Mike Brazell, owner of Palmetto Pool Solutions, standing beside the company's parade float and banner",
                        "w": 600, "h": 760, "caption": "Mike with the Palmetto Pool Solutions float"},
              "story_html": "<p>I'm the owner of Palmetto Pool Solutions and a lifelong Lexington County resident.</p><p>I started this company because I kept hearing the same story from homeowners across Lexington and Richland counties: they'd hire a pool company, pay on time, and then wonder if anyone was actually coming. No callbacks. No documentation. No accountability.</p><p>So I made one simple commitment: every pool we service gets treated like it's our own. Like our kids are swimming in it. That means showing up on the same day every week, leaving a door hanger after every visit, and answering the phone. If we miss your call, we call you right back.</p>",
              "signature": "Mike Brazell", "signature_role": "Owner · Certified Pool Operator (CPO)",
              "links": [("Get a free pool evaluation", "contact"), ("Read our story", "about")]},
    "why": {"eyebrow": "Why we exist",
            "quote_html": "No-shows. Vague pricing. Wondering if anyone actually came by. <em>That's not how pool service should work.</em>",
            "body": "You're not asking for much. You want a pool that's clean, safe and ready whenever you are. So we built our whole service around the things other pool companies skip.",
            "items": [("phone", "We answer our phone.", "Call or text and we pick up. Hit voicemail? Expect a callback within the hour."),
                      ("doc", "We document every visit.", "A door hanger checking off every service we performed, with comments and your next service date. Every single time."),
                      ("calendar", "We show up on schedule.", "Same route day each week, with standardized checklists and random quality checks."),
                      ("home", "We're your neighbor, not a franchise.", "No 1-800 number and no call center. You talk to people who live here and know Midlands pools season by season.")]},
    "cards": {"eyebrow": "Built for Midlands pools", "title": "What your pool is up against in Lexington & Columbia",
              "lead": "Pools here fight the same four things every year. Our weekly routes are planned around them.",
              "items": [("leaf", "Spring pine pollen", "Yellow pollen coats pools every March and April, clogs filters and feeds early algae. We brush and clean filters more often in pollen season.", ("Midlands pool care calendar", "pool-care-calendar")),
                        ("drop", "Summer thunderstorms", "An afternoon storm can drop inches of rain in an hour and dilute your chlorine. We rebalance after heavy rain so a storm doesn't turn into a green pool.", ("Why storms cloud your pool", "post/why-is-my-pool-water-cloudy-lexington-sc")),
                        ("thermo", "\"Famously Hot\" August", "Water in the upper 80s burns through chlorine. Weekly testing keeps you ahead of the algae that loves warm water.", ("August pool care", "post/august-pool-care-lexington-sc")),
                        ("calendar", "A long swim season", "Midlands pools often stay swimmable into October, so closing too early is a common mistake. We'll help you pick the right week.", ("When to close your pool", "post/when-to-close-pool-lexington-sc"))]},
    "steps": {"eyebrow": "Getting started", "title": "From first call to swimming in about 10 minutes of your time",
              "items": [("Call or text", "(803) 394-0765. We answer, or call back within the hour."),
                        ("Free pool evaluation", "We inspect your pool and equipment and tell you exactly what we see. No pressure, no jargon."),
                        ("Get one flat rate", "One flat monthly number based on your actual pool. No surprise fees."),
                        ("Enjoy your pool", "We handle the rest. You'll find the visit report on your door.")]},
    "order": ["trust", "owner", "why", "services", "reviews", "cards", "steps", "areas", "blog", "faq", "cta"],
  },
  "tiers": {
    "enabled": False, "slug": "pool-maintenance-plans", "nav_label": "Maintenance Plans",   # OFF on the live site (Mike, Nov 27 2026). Saved with-plans version: branch palmetto-plans-preview
    "title": "Pool Maintenance Plans in Lexington & Columbia, SC",
    "meta": "Compare weekly pool maintenance plans in Lexington & Richland County, SC: Balance, Full Service and Full Service Plus. Flat monthly rate, free evaluation.",
    "h1": "Pool Maintenance Plans in Lexington &amp; Columbia, SC",
    "lead": "Three clear plans, one flat monthly rate, and a visit report every week. Pick how much you want us to handle and we'll take care of the rest.",
    "home_title": "Pick the level of care that fits how you use your pool",
    "home_lead": "Every plan includes weekly visits, CPO-certified water chemistry and a visit report. You choose how much else we handle.",
    "price_label": "One flat monthly rate", "price_note": "Quoted after your free pool evaluation. No teaser pricing.",
    "card_cta": "Get my {name} quote",
    "items": PLANS,
    "compare_lead": "Every plan comes with a CPO-certified technician, the same route day each week and a door-hanger visit report.",
    "compare": [
        ("Weekly water test & chemical balancing", 1, 1, 1), ("Skimmer & pump baskets emptied", 1, 1, 1), ("Door-hanger visit report", 1, 1, 1),
        ("Surface skimming", 0, 1, 1), ("Brush walls, steps & tile line", 0, 1, 1), ("Vacuum pool floor", 0, 1, 1),
        ("Equipment check & small adjustments", "Quick look", 1, 1), ("Priority repair scheduling", 0, 1, 1),
        ("Salt cell cleaning (2× per year)", 0, 0, 1), ("Winter dummy-cell swap", 0, 0, 1),
        ("Cartridge filter cleaning (every 90 days)", 0, 0, 1), ("Discounted opening & closing", 0, 0, 1)],
    "quiz": {"eyebrow": "Plan finder", "title": "Not sure which plan? Answer two questions.",
             "questions": [{"q": "How hands-on do you want to be?", "options": [("Handle everything for me", "full-service"), ("I'll clean, you do the chemistry", "balance")]},
                           {"q": "What kind of system does your pool have?", "options": [("Saltwater", "full-service-plus"), ("Chlorine + cartridge filter", "full-service-plus"), ("Chlorine + sand/DE filter", "full-service"), ("Not sure", "full-service")]}]},
    "pricing_explainer": {"title": "How our pricing works",
        "body_html": "<p>Pool service pricing varies with pool size, type (in-ground or above-ground, salt or chlorine), tree cover and the age of your equipment. A pool under three pines needs more work than one in an open yard.</p><p>So we start with a <strong>free pool evaluation</strong>. We look at your pool and equipment, then give you <strong>one flat monthly number</strong>. That's what you pay, every month. No teaser rates that spike after month one, and no surprise fees.</p>",
        "factors_title": "What affects your monthly rate",
        "factors": ["Pool size and gallons", "In-ground or above-ground", "Saltwater or traditional chlorine", "Filter type (cartridge, sand or DE)", "Trees and debris load", "Equipment age and condition"]},
    "faqs": PLANS_FAQS,
  },
  "services_hub": {"slug": "services", "nav_label": "Services", "title": "Pool Services in Lexington & Columbia, SC",
    "meta": "Pool cleaning, weekly maintenance, commercial pool service, green pool recovery, pump & filter repair and equipment upgrades in Lexington & Richland County, SC.",
    "h1": "Pool Services in Lexington &amp; Richland County",
    "lead": "Weekly maintenance, commercial pool cleaning, green pool recovery, pump and filter repair, salt cell care and equipment upgrades, all from one CPO-certified local team.",
    "home_count": 6, "home_title": "Pool care for homes and community pools", "home_lead": "From weekly maintenance at your house to commercial pool cleaning for HOA and apartment pools, we've got your pool covered all year."},
  "services": SERVICES,
  "areas": {
    "enabled": True, "hub_slug": "service-areas", "nav_label": "Service Areas", "link_prefix": "Pool Service",
    "hub_title": "Pool Service Areas: Lexington & Richland County", "hub_meta": "Weekly pool service across Lexington County (Lexington, Chapin, Irmo, Gilbert, Batesburg-Leesville and more) plus Columbia, Forest Acres and Blythewood.",
    "hub_h1": "Pool Service Areas in Lexington &amp; Richland County", "hub_lead": "Family-owned in Lexington County, with weekly routes across both counties: from Batesburg-Leesville, Gilbert and Chapin to Columbia, Forest Acres and Blythewood.",
    "home_title": "Proudly serving Lexington & Richland counties",
    "groups": [{"name": "Lexington County", "note": "Home base", "slugs": ["pool-service-lexington-sc", "pool-service-chapin-sc", "pool-service-west-columbia-sc", "pool-service-cayce-sc", "pool-service-irmo-sc", "pool-service-gilbert-sc", "pool-service-batesburg-leesville-sc"],
                "also": ["Swansea", "Pelion", "Gaston", "Pine Ridge", "South Congaree", "Springdale", "Summit", "Red Bank", "Oak Grove", "Seven Oaks"], "also_tail": " and every other community in Lexington County."},
               {"name": "Richland County", "note": "Weekly routes", "slugs": ["pool-service-columbia-sc", "pool-service-forest-acres-sc", "pool-service-blythewood-sc", "pool-service-irmo-sc"]}],
    "footer_slugs": ["pool-service-lexington-sc", "pool-service-columbia-sc", "pool-service-irmo-sc", "pool-service-chapin-sc", "pool-service-west-columbia-sc"],   # compact footer: no keyword-stuffed city list
    "footer_note": "All of Lexington County, plus Columbia and nearby Richland County.",
    "outside_note": "Anywhere in Lexington County is in our service area. In Richland County or near a county line? Call or text; our routes may run right past you.",
    "service_where_text": "We serve homeowners throughout Lexington and Richland counties, including",
    "page_title": "Pool Service & Maintenance in {city}, {region}",
    "page_meta": "Weekly pool cleaning & maintenance in {city}, {region}. CPO-certified, family-owned, flat monthly rate. Call or text (803) 394-0765.",
    "page_h1": "Pool Service &amp; Maintenance in {city}, {region}",
    "local_title": "Pool care in {city}: what's different here", "aside_title": "Pool service in {city}",
    "tiers_blurb_html": "Choose <strong>Balance</strong> if you like cleaning your own pool and want the chemistry handled, <strong>Full Service</strong> if you want us to do it all, or <strong>Full Service Plus</strong> for saltwater and cartridge-filter pools that need scheduled preventive care.",
    "shared_faqs": [("How much is pool service in {city}?", "Every pool is different, so we start with a free evaluation and quote one flat monthly rate. No teaser pricing, no surprise fees.")],
    "pages": AREAS,
  },
  "resource": {
    "enabled": True, "slug": "pool-care-calendar", "nav_label": "Pool Care Calendar",
    "title": "Midlands Pool Care Calendar: Lexington & Columbia, SC",
    "meta": "When to open, how to handle pollen season, storms and summer heat, and how to winterize a pool in Lexington, Columbia and the South Carolina Midlands.",
    "h1": "The Midlands Pool Care Calendar", "lead": "A month-by-month guide to pool care in Lexington, Columbia and the rest of the Midlands, from pollen season to peak heat to winter.",
    "cards": CALENDAR, "faq_title": "Seasonal pool care questions",
    "faqs": [("When should I open my pool in the Midlands?", "Most Lexington and Columbia pool owners open in March or April, before water warms and algae starts, and ideally before peak pollen season."),
             ("Should I close my pool for winter in South Carolina?", "Many Midlands owners run a winter maintenance routine instead of a full closing, since winters are mild. Either way, protect equipment on freezing nights and swap in a dummy salt cell."),
             ("Why does my pool turn green after a storm?", "Heavy summer rain dilutes chlorine and washes in debris and phosphates. Test and rebalance after big storms.")],
    "cta_title": "Rather not keep track of all this?", "cta_text": "Every item on this calendar is part of our weekly service. We'll handle the season, and you just swim.",
  },
  "blog": {
    "enabled": True, "index_slug": "blog", "post_prefix": "post",   # keeps the old site's URLs: /blog and /post/<slug>
    "category_prefix": "posts/category",                           # keeps /posts/category/<slug> archive URLs as real pages
    "categories": {
        "Pool Maintenance Tips": {"slug": "pool-maintenance-tips", "h1": "Pool Maintenance Tips for Lexington, SC", "lead": "Weekly, monthly and seasonal pool care advice from a CPO-certified, family-owned Lexington County team."},
        "Lexington, SC Pool Care": {"slug": "lexington-sc-pool-care", "h1": "Lexington, SC Pool Care", "lead": "Pool care written for Lexington and the Midlands: our pollen, our storms, our long swim season."},
        "Pool Problems & Fixes": {"slug": "pool-problems-fixes", "h1": "Pool Problems & Fixes", "lead": "Cloudy water, green water and other common pool problems, and how to fix them."},
        "Seasonal Pool Care": {"slug": "seasonal-pool-care", "h1": "Seasonal Pool Care in the Midlands", "lead": "Opening, closing and everything in between, timed for South Carolina seasons."},
        "Pool Equipment": {"slug": "pool-equipment", "h1": "Pool Equipment Advice", "lead": "Pumps, filters and salt systems: warning signs, repair-or-replace and how to make equipment last."},
    },
    "nav_label": "Blog", "title": "Pool Care Tips for Lexington, SC Homeowners",
    "meta": "Pool care tips for Lexington & Richland County, SC homeowners from Mike Brazell and the family-owned, CPO-certified Palmetto Pool Solutions team.",
    "h1": "Pool care tips &amp; advice for Lexington, SC homeowners",
    "lead": "Practical advice for Midlands pools, from pollen season to closing time, written by a family-owned Lexington County pool team.",
    "default_author": "Palmetto Pool Solutions", "home_title": "Pool care tips from our team",
    "area_related_title": "Pool care tips for {city} homeowners",
  },
  "about": {"title": "About Mike Brazell & Palmetto Pool Solutions, Lexington SC",
    "meta": "Meet Mike Brazell, lifelong Lexington County resident and owner of family-owned, CPO-certified Palmetto Pool Solutions. We answer our phone.",
    "h1": "Family-Owned Pool Service in Lexington County, SC", "lead": "Palmetto Pool Solutions is owned by Mike Brazell, a lifelong Lexington County resident. It's built on a simple idea: answer the phone, show up, and do what we said we'd do. Every time.",
    "story_title": "Hi, I'm Mike Brazell",
    # Mike's own words from the current /about page.
    "story_html": "<p>I'm the owner of Palmetto Pool Solutions and a lifelong Lexington County resident.</p><p>I started this company because I kept hearing the same story from homeowners across Lexington and Richland counties: they'd hire a pool company, pay on time, and then wonder if anyone was actually coming. No callbacks. No documentation. No accountability. Just a pool that may or may not be safe.</p><p>I knew there was a better way, and that's exactly what Palmetto Pool Solutions was built to be.</p><h3>The Palmetto Pool difference</h3><p>I've lived in Lexington County my whole life. I know the neighborhoods, the summers, and the kind of Southern hospitality that means you actually do what you say you're going to do.</p><p>When I started Palmetto Pool Solutions, I made one simple commitment: every pool we service gets treated like it's our own. Like our kids are swimming in it. Like we're hosting the cookout.</p><p>That means showing up consistently. Documenting every visit. Answering the phone, and if we happen to miss your call, calling you right back before you've even had time to wonder.</p><p><strong>Our goal is simple:</strong> the only question you should ever have about your pool is \"Am I swimming today?\" Not \"Did they come?\" or \"Is the water safe?\"</p><p>We're your neighbors. There's no 1-800 number or corporate script here. When something comes up, you talk to someone who actually cares about your pool, because it reflects directly on our family name.</p>",
    "photo": {"file": "photos/mike-brazell-owner-lexington-parade.jpg", "alt": "Mike Brazell, owner of Palmetto Pool Solutions, beside the company's parade float and banner", "w": 600, "h": 760, "caption": "Mike Brazell, owner and Certified Pool Operator"},
    # "team": [{"name": ..., "role": ..., "bio": ..., "photo": "photos/..."}],   # add Mike's family/crew once names + photos are confirmed
    "list_title": "Our quality assurance system",
    "list": ["Door-hanger visit report after every service", "Standardized technician checklists on every pool", "Random weekly quality checks on our routes", "Callback within the hour if we miss your call", "Mike is a Certified Pool Operator (CPO)", "Licensed and fully insured"]},
  "contact": {"title": "Free Pool Evaluation in Lexington, SC",
    "meta": "Schedule a free pool evaluation with family-owned Palmetto Pool Solutions in Lexington or Richland County, SC. Call or text (803) 394-0765.",
    "h1": "Schedule Your Free Pool Evaluation", "lead": "Tell us a little about your pool and we'll reach out to set up a time. Prefer to talk? Call or text, because we answer our phone.",
    "selects": [("Pool type", ["In-ground, chlorine", "In-ground, saltwater", "Above-ground", "Commercial / HOA / apartment pool", "Not sure"])],
    "select_names": {"Pool type": "pool_type"},
    "message_label": "Anything we should know? (green water, equipment issues, gate code notes)",
    "consent_text": "Yes, Palmetto Pool Solutions may text me about this request and my service. Message & data rates may apply. Reply STOP to opt out. Consent is not a condition of service.",
    "submit": "Request my free evaluation", "note": "We'll call or text to schedule. No pressure, no obligation.",
    "success": "Thanks! We got your request and will call or text you shortly.",
    "next_steps": ["We call or text to pick a time", "We inspect your pool & equipment", "You get one flat monthly number"]},
  "thank_you": {"title": "Thank you", "h1": "Thanks, we got your request.",
    "lead": "Mike's team will call or text you shortly to set up your free pool evaluation.",
    "text": "Need us sooner? We answer our phone."},
  "reviews": REVIEWS,
  "faqs": GENERAL_FAQS,
  "legal_pages": [("privacypolicy", "Privacy Policy"), ("termsandconditions", "Terms of Service"), ("accessibility", "Accessibility Statement")],
  "redirects": [("/contact-page", "/contact/"), ("/pool-service-columbia-sc2", "/pool-service-columbia-sc/"), ("/home", "/"), ("/pool-maintenance-plans", "/services/weekly-pool-maintenance/", 302),   # plans page off for now; 302 so it can come back
                ("/posts", "/blog/"), ("/terms", "/termsandconditions/"), ("/sitemap", "/sitemap.xml"),
                # links inside the old blog posts pointed at these (they 404 on the old site too)
                ("/weekly-pool-maintenance", "/services/weekly-pool-maintenance/"), ("/pump-filter-services", "/services/pool-pump-filter-repair/"),
                ("/green-to-clean", "/services/green-to-clean-pool-recovery/"),
                # old GHL redirects (still getting clicks, Nov 2026): root-level service URLs and retired pages
                ("/specialized-pool-cleaning", "/services/specialized-pool-cleaning/"),
                ("/pool-surface-gunite-repair", "/services/pool-surface-gunite-repair/"),
                ("/services/pool-surface-gunite-repair2", "/services/pool-surface-gunite-repair/"),
                ("/pool-pump--filter-repair", "/services/pool-pump-filter-repair/"),
                ("/pool-pump-filter-repair", "/services/pool-pump-filter-repair/"),
                ("/pool-equipment-upgrades", "/services/pool-equipment-upgrades/"),
                ("/pool-liner-repair", "/services/pool-liner-repair/"),
                ("/green-to-clean-pool-recovery", "/services/green-to-clean-pool-recovery/"),
                # Search Console soft-404 report (Nov 30, 2026): old GHL duplicate service pages, blog paths and the 2026 blog folder
                ("/services/weekly-pool-maintenance2", "/services/weekly-pool-maintenance/"),
                ("/services/pool-pump-filter-repair2", "/services/pool-pump-filter-repair/"),
                ("/services/pool-equipment-upgrades2", "/services/pool-equipment-upgrades/"),
                ("/services/pool-liner-repair2", "/services/pool-liner-repair/"),
                *OLD_POST_PATHS,   # /posts/<slug> and /blog/<slug> for every post (old GHL blog URLs)
                ("/post/palmettopoolsolutions.com/contact", "/contact/"),
                # old GHL category slugs under /posts/category/ (Cloudflare matching is case-sensitive, so these can't loop onto the lowercase pages)
                ("/posts/category/Lexington-SC-pool-care", "/posts/category/lexington-sc-pool-care/"),
                ("/posts/category/Lexington-SC", "/posts/category/lexington-sc-pool-care/"),
                ("/posts/category/lexington-sc", "/posts/category/lexington-sc-pool-care/"),
                ("/posts/category/pooltips", "/posts/category/pool-maintenance-tips/"),
                ("/posts/category/pool-maintenance", "/posts/category/pool-maintenance-tips/"),   # broken relative link from an old GHL post
                ("/blog042026/category/pooltips", "/posts/category/pool-maintenance-tips/"),
                ("/blog042026/category/pool-maintenance", "/posts/category/pool-maintenance-tips/"),
                ("/blog042026/category/Lexington-SC", "/posts/category/lexington-sc-pool-care/"),
                ("/blog042026/category/lexington-sc", "/posts/category/lexington-sc-pool-care/"),
                ("/blog042026/category/pool-equipment", "/posts/category/pool-equipment/"),
                ("/blog042026/category/pool-maintenance-tips", "/posts/category/pool-maintenance-tips/"),
                ("/blog042026/category/Lexington-SC-pool-care", "/posts/category/lexington-sc-pool-care/"),
                ("/blog042026/category/lexington-sc-pool-care", "/posts/category/lexington-sc-pool-care/"),
                ("/blog042026", "/blog/"),
                ("/servicesoldpage", "/services/"), ("/services-404059", "/services/"),
                # Wildcard rules LAST. Cloudflare Pages counts every line after the first wildcard as a
                # dynamic redirect and drops anything past 100 dynamic lines (rules 115+ 404'd until Dec 18, 2026).
                ("/posts/author/*", "/about/"), ("/posts/tag/*", "/blog/"),
                ("/blog042026/author/*", "/about/"),
                ("/blog042026/*", "/blog/")],   # catch-all for anything else in the old 2026 blog folder (keep after the specific rules)
}
