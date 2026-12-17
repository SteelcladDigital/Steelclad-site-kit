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
    "knows_about": ["Pool maintenance", "Pool water chemistry", "Salt chlorine generators", "Green pool recovery", "Variable-speed pool pumps"],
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
  "favicon_svg": '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 32 32"><clipPath id="r"><rect width="32" height="32" rx="7"/></clipPath><image clip-path="url(#r)" width="32" height="32" href="data:image/png;base64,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"/></svg>',   # Mike's full logo (logo-schema.jpg) centered on his navy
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
    "meta": "Pool cleaning, weekly maintenance, green pool recovery, pump & filter repair and equipment upgrades in Lexington & Richland County, SC.",
    "h1": "Pool Services in Lexington &amp; Richland County",
    "lead": "Weekly maintenance, green pool recovery, pump and filter repair, salt cell care and equipment upgrades, all from one CPO-certified local team.",
    "home_count": 6, "home_title": "Full-service residential pool care", "home_lead": "From routine weekly maintenance to emergency green pool recovery, we've got your pool covered all year."},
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
    "selects": [("Pool type", ["In-ground, chlorine", "In-ground, saltwater", "Above-ground", "Not sure"])],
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
                ("/posts/author/*", "/about/"), ("/posts/tag/*", "/blog/"),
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
                ("/blog042026/author/*", "/about/"),
                ("/blog042026/*", "/blog/"),   # catch-all for anything else in the old 2026 blog folder (keep after the specific rules)
                ("/blog042026", "/blog/"),
                ("/servicesoldpage", "/services/"), ("/services-404059", "/services/")],
}
