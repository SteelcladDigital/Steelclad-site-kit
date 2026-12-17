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
  "favicon_svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1307 1307"><rect width="1307" height="1307" rx="286" fill="#1b227d"/><path transform="translate(282 118)" fill="#fff" fill-rule="evenodd" d="M380 1071C348 1071 343 1070 340 1069C336 1067 336 1065 340 1062C342 1061 344 1058 346 1056C348 1053 349 1052 351 1052C354 1052 355 1051 359 1046C360 1045 361 1045 362 1046C368 1047 371 1047 373 1045C376 1041 377 1041 382 1045C385 1046 388 1047 390 1047C394 1047 396 1046 405 1042C408 1040 409 1037 407 1035C405 1033 405 1031 407 1031C407 1031 409 1032 411 1033C417 1037 425 1038 427 1035C430 1032 429 1024 426 1020C423 1016 424 1013 428 1012C432 1011 432 1009 428 1000C427 995 426 992 426 991C428 989 430 990 434 996C440 1003 443 1009 444 1016C445 1024 446 1028 449 1028C451 1028 464 1016 476 1001C480 997 481 994 481 993C480 988 477 990 468 998C458 1007 455 1008 453 1008C452 1007 452 1006 452 998C453 990 454 983 458 974C461 968 462 951 460 949C458 948 458 948 456 950C455 952 452 956 451 960C449 963 447 968 446 971C444 976 441 977 439 974C436 969 429 945 426 931C425 921 425 920 426 918C427 918 428 917 429 918C431 918 438 930 442 939C445 945 447 947 450 947C451 946 451 946 451 941C451 939 451 936 450 936C449 935 449 934 449 932C449 929 452 929 459 932C473 937 475 936 473 921C472 913 469 905 466 903C464 902 461 904 460 907C458 911 455 913 454 911C453 911 453 907 453 903C453 897 453 895 455 890C460 880 467 876 468 882C469 889 475 885 476 878C478 870 474 865 469 867C468 867 467 868 467 868C467 868 466 869 464 870C462 871 461 871 459 869C458 868 456 866 456 864C455 861 454 860 452 860C451 860 450 860 449 861C448 864 445 880 444 888C444 898 443 898 442 898C438 898 423 872 420 859C417 849 420 848 429 857C433 860 436 863 437 863C439 863 445 858 449 853C452 850 452 849 452 844C451 837 448 830 446 830C445 830 444 830 444 832C444 834 442 836 441 836C439 836 434 828 430 820C426 812 420 793 420 791C422 788 423 789 433 805C436 810 442 818 447 823C457 834 459 839 463 851C465 858 468 860 471 858C474 855 471 842 460 820C455 810 453 803 452 799C451 794 450 792 447 792C443 792 442 790 438 782C431 768 427 757 428 755C430 750 437 759 445 775C448 780 453 788 458 793C463 799 467 805 468 806C471 811 474 810 476 805C479 799 478 798 475 792C473 790 472 787 472 786C472 784 465 779 462 779C459 779 455 774 451 762C447 752 447 748 452 742C454 739 456 736 456 735C456 735 457 733 458 731C460 726 462 715 460 713C458 711 458 711 456 712C455 714 452 718 450 721C446 730 445 731 442 731C441 731 439 729 436 723C434 718 432 713 432 712C432 709 436 705 441 704C444 703 450 697 452 694C456 686 450 684 445 692C443 694 441 696 441 696C440 696 439 692 437 687C436 682 433 673 430 667C426 660 424 655 424 654C426 652 427 653 432 656C434 658 436 659 437 659C437 659 440 661 444 664C447 668 451 670 453 670C458 671 458 672 461 677C462 680 463 683 463 687C463 694 465 698 468 696C471 695 476 687 476 684C476 683 474 677 471 671C468 664 465 658 464 656C464 651 461 650 459 653C457 656 453 655 452 651C452 650 451 647 450 644C448 639 444 638 442 642C439 647 435 642 432 628C430 621 427 611 425 610C423 608 424 604 426 603C426 603 428 604 429 604C433 607 437 606 439 603C440 602 440 599 440 594C439 586 436 579 427 563C419 549 419 550 420 548C422 547 422 547 425 549C426 550 430 553 433 555C439 560 447 572 448 578C449 583 448 593 446 600C445 604 445 605 446 607C447 609 449 610 449 610C451 610 455 606 459 599C463 593 465 591 467 593C469 593 468 598 466 602C465 604 464 606 464 607C464 607 462 611 460 615C454 626 453 634 459 636C463 639 468 638 471 636C474 632 475 629 471 623C469 621 468 618 468 618C468 613 487 594 491 594C494 594 494 596 490 601C484 609 481 616 481 620C482 621 485 626 490 630C497 637 497 637 496 640C496 645 493 652 491 656C489 661 486 668 485 673C483 679 484 683 487 689C489 694 489 694 488 697C485 705 481 718 481 724C480 731 477 740 475 742C474 743 473 743 472 741C469 737 464 737 461 740C459 743 459 744 459 748C460 752 463 758 467 764C470 769 472 768 481 757C485 752 489 748 490 748C492 748 493 757 490 767C486 787 486 786 488 794C490 801 490 802 489 807C488 811 486 817 483 823C479 831 479 832 480 834C482 835 482 835 485 833C488 830 490 829 492 831C494 834 493 839 488 850C483 861 483 862 492 863C495 863 498 864 498 864C499 865 494 877 488 886C486 890 486 892 485 899C485 907 486 910 489 910C489 910 492 908 495 905C498 902 502 900 502 900C504 900 504 901 503 906C503 912 501 916 496 925C494 929 492 933 491 934C490 943 487 948 482 955C475 965 473 968 475 972C476 973 478 974 478 974C479 974 482 972 485 969C493 962 496 963 493 973C493 974 492 979 491 982L491 989L496 994L500 999L500 1008C500 1018 498 1025 493 1035C490 1041 490 1044 494 1045C497 1047 501 1045 504 1039C507 1034 513 1028 514 1028C514 1029 515 1030 516 1032C516 1035 517 1036 524 1034C533 1032 538 1031 539 1032C539 1032 540 1034 540 1036C540 1040 540 1041 542 1041C544 1041 547 1040 549 1039C555 1036 555 1036 558 1041C560 1044 560 1044 562 1044C568 1042 569 1042 571 1044C574 1048 579 1051 582 1051C586 1051 588 1053 588 1057C588 1059 589 1061 592 1062C593 1063 595 1065 595 1065C594 1068 582 1069 555 1070C522 1071 433 1072 380 1071ZM275 616C265 606 260 604 258 610C257 614 255 614 251 608C248 606 246 603 244 602C242 601 242 601 240 603C237 605 237 605 236 603C235 602 234 600 233 598C231 595 231 594 229 594C226 594 225 595 224 605C223 618 221 617 218 604C216 595 214 593 211 595C210 595 209 597 209 599C207 605 203 603 203 594C203 590 200 590 197 595C193 602 192 600 195 586C195 581 194 579 189 579C187 579 187 579 187 575C188 572 187 570 186 569C184 567 182 567 178 571C174 576 171 574 174 569C174 568 176 565 176 563C179 554 181 549 183 547C183 545 184 543 184 541C184 537 182 536 177 538C166 543 166 541 176 530C182 524 184 522 184 520C184 516 182 515 176 517C173 518 170 519 169 518C168 518 168 516 169 514C171 513 174 506 174 504C174 503 173 501 172 500C171 500 170 498 170 498C170 497 173 495 176 494C181 492 184 490 186 487L189 483L200 483C215 483 218 480 209 473C204 469 203 467 207 466C212 465 212 465 212 463C212 461 210 459 206 457C203 456 199 453 198 452L194 449L197 449C204 449 226 458 235 464C241 468 241 468 245 467C246 466 249 466 249 467C250 467 255 472 260 477C274 490 276 491 284 491C290 491 293 491 300 487C309 483 314 482 314 484C314 485 312 487 309 488C305 490 302 493 303 495C304 495 307 497 311 498C314 499 319 501 322 503C324 504 327 505 328 505C331 504 344 489 346 484C348 481 348 478 348 469C348 455 347 454 342 456C338 459 337 458 337 453C337 445 336 434 336 433C335 432 334 432 332 432C330 432 329 432 329 428C329 420 327 417 323 419C321 421 320 423 319 437C318 446 316 455 316 456C314 460 312 457 312 448C311 437 309 427 308 425C306 423 305 425 302 431C299 437 297 436 296 429C296 423 295 422 292 424C290 425 289 426 288 425C287 425 287 421 292 406C295 397 296 393 295 392C294 390 288 389 285 391C280 395 277 392 280 387C283 383 288 372 290 368C292 363 290 361 283 364C279 365 281 362 287 356C294 347 295 343 288 343C282 343 270 351 267 357C265 361 265 364 264 384C263 397 263 411 262 416C261 422 260 432 260 438C260 438 259 439 259 439C257 439 254 434 253 429C253 424 252 423 249 423C246 424 244 427 241 435C239 439 237 439 235 435C233 431 231 431 226 434C224 435 221 436 221 435C220 435 220 433 221 431C221 428 221 427 220 426C218 425 217 425 214 429C206 436 207 428 216 409C220 400 220 397 216 396C215 395 213 394 212 393C209 391 207 391 205 393C201 396 199 396 199 392C199 389 197 387 195 387C193 387 183 394 177 401C171 406 168 408 168 406C168 406 171 401 179 390C180 388 180 388 179 386C177 384 175 385 170 388C163 392 162 390 167 383C168 381 171 377 172 375C174 373 176 369 178 368C180 366 181 364 181 364C181 363 179 361 178 361C177 360 176 359 176 356C176 353 175 352 173 352C171 352 162 356 161 358C160 359 155 359 155 358C155 356 168 341 174 337C179 333 180 332 180 330C180 328 180 328 175 328C158 328 181 317 201 315C211 315 222 317 231 321C237 325 246 333 252 340C254 343 257 347 259 348C262 350 262 350 266 349C271 346 277 341 277 339C277 338 276 337 274 336C272 335 271 334 271 334C271 332 274 331 277 331C280 331 288 328 288 326C288 326 287 324 286 323C283 320 283 320 286 319C289 318 290 316 288 315C286 313 287 311 290 310C291 309 296 308 301 307C329 303 335 302 341 300C349 297 355 293 355 289C355 285 356 285 362 288C365 289 368 290 369 290C372 289 373 284 372 280C371 273 359 269 338 269C328 268 316 270 314 272C313 273 313 273 314 275C315 276 320 279 326 282C332 286 335 288 335 289C335 290 335 291 335 291C335 291 330 292 326 293C314 294 308 294 305 293C301 290 296 289 291 290C283 292 274 296 266 301C254 309 253 307 261 293C266 283 267 281 263 280C260 280 254 283 249 286C242 291 241 290 243 281C245 277 245 276 251 274C255 272 258 271 259 271C260 271 262 270 263 270C265 269 269 267 272 266C275 265 279 263 280 262C282 260 282 260 280 258C279 256 278 256 270 257C251 260 250 258 264 251C271 248 274 246 274 244C274 243 274 241 273 240C270 237 254 238 241 243C235 245 235 245 235 243C235 242 235 241 236 241C237 240 237 239 238 238C239 236 239 236 237 235C236 234 233 234 232 234C230 234 229 234 229 233C229 231 232 229 236 229C239 229 241 228 243 226C244 225 246 222 247 221C249 219 250 219 254 219C256 220 261 221 263 221C272 223 274 219 266 213C262 210 262 209 263 208C264 208 267 208 270 209C273 210 276 211 277 211C277 211 280 212 283 213C286 214 291 216 294 217C296 218 300 220 302 221C308 224 312 223 312 218C312 215 307 204 301 190C298 185 296 180 296 179C297 179 301 182 305 187C310 193 313 195 314 195C316 194 319 183 320 171C321 159 324 150 326 150C327 150 328 153 328 162C328 178 328 179 332 180C336 180 337 181 337 187C337 191 338 192 341 192C343 192 344 191 347 183C350 178 352 173 352 172C353 169 358 165 358 167C358 168 356 177 353 188C350 199 348 209 348 209C349 211 352 211 354 210C355 209 356 204 358 200C363 187 365 186 363 199C362 204 362 207 363 210C365 216 366 217 370 215C372 214 373 213 374 213C374 213 373 219 371 226C367 242 367 246 371 251C373 254 374 255 376 255C379 255 379 254 380 252C381 250 383 247 385 246C388 244 388 244 388 237C388 234 387 227 386 223C384 216 384 211 384 204C384 200 386 200 388 205C390 213 395 216 397 211C400 207 400 209 400 221C400 231 401 232 403 232C404 232 406 231 407 230C410 225 411 226 411 236C411 244 411 245 413 247C414 248 415 249 416 249C418 249 416 254 413 262C405 280 405 287 414 278C421 271 422 273 417 283C413 290 410 300 409 308C408 310 407 317 406 321C403 332 401 335 392 340C388 342 383 346 380 349C377 352 374 354 373 354C372 354 372 353 372 351C372 347 370 346 366 349C362 352 355 360 355 361C355 362 350 364 349 363C348 362 346 362 344 362C342 362 341 362 341 361C341 359 347 352 353 347C367 336 368 334 368 333C367 330 360 331 350 336C338 341 337 340 347 331C351 327 354 324 354 323C354 321 351 319 348 319C343 319 345 316 350 313C357 308 359 306 359 304C358 301 353 302 348 304C333 311 324 326 321 349C320 358 320 358 322 363C324 366 327 371 330 375C340 386 343 391 346 404C349 415 351 419 355 419C358 419 363 415 365 410C366 407 366 407 364 404L362 402L366 398C368 396 369 393 369 393C368 391 365 391 361 393C360 393 359 393 358 391C356 387 360 380 367 377C380 370 386 367 392 362L399 358L409 358C421 358 422 357 423 344C424 336 424 333 423 332C422 331 421 331 418 334C415 336 413 337 413 336C412 336 412 332 413 329C414 328 415 326 416 324C418 319 425 308 431 302C437 296 449 288 453 287C454 287 457 286 458 285C465 282 485 280 494 282C497 282 501 283 505 283C511 284 514 282 520 274C523 270 524 268 524 267C523 263 519 263 507 265C502 266 496 267 495 267C493 266 491 264 489 261C486 257 484 255 483 255C480 255 477 258 477 262C476 266 475 265 470 262C465 258 461 257 460 260C460 261 459 263 459 264C457 269 454 264 446 244C443 235 437 224 432 218C427 212 426 209 429 210C434 212 436 212 437 210C439 208 439 207 437 201C436 197 434 192 432 188C430 185 429 182 429 182C430 182 432 183 434 184C436 185 438 186 439 186C439 185 439 182 438 178C437 175 437 172 437 171C438 170 444 176 444 179C445 183 449 187 451 187C453 186 454 180 453 174C452 168 452 158 453 158C454 157 456 159 456 164C457 170 460 176 463 176C464 176 465 175 465 160C465 142 465 143 466 143C468 144 472 160 472 168C472 181 477 186 483 180C488 173 489 176 486 186C484 191 484 195 487 195C488 195 497 187 502 181C506 176 508 175 508 178C508 180 506 184 498 198C492 208 491 211 495 212C498 213 514 194 521 182C525 175 526 174 528 177C529 178 530 179 531 179C531 178 534 174 537 170C541 163 543 161 544 161C545 161 545 164 544 170C543 174 543 174 544 175C547 178 546 180 540 185C535 190 522 207 521 210C520 213 521 214 525 213C529 210 530 211 530 214C529 217 530 218 533 218C534 217 538 213 543 208C547 203 551 199 552 199C552 199 553 200 554 202C555 205 559 205 562 202C563 201 566 200 568 199L571 197L569 200C568 201 562 208 555 216C533 238 528 245 532 248C534 249 535 248 541 242C550 234 556 229 565 223C569 221 573 218 574 217C576 216 577 215 578 215C578 215 581 213 584 211C588 209 592 207 593 207C594 206 599 205 602 204C606 202 610 201 611 201C615 201 613 205 608 208C601 213 596 220 596 223C597 226 601 226 608 225C615 224 616 224 616 226C616 226 616 227 615 227C614 227 612 232 613 233C614 234 619 234 635 235C647 235 657 236 658 236C660 238 659 240 655 242C652 243 652 243 652 246C653 250 653 250 648 252C645 254 644 254 644 256C645 259 651 264 665 273C675 279 683 286 686 291C687 293 687 293 686 294C685 294 682 293 680 292C678 291 673 290 669 289C666 288 661 287 658 286C655 284 653 284 651 285C648 286 646 291 646 295C647 298 647 299 646 300C644 301 643 300 641 296C639 292 633 287 632 287C629 287 629 289 629 295C629 301 628 302 626 302C625 302 624 303 622 305C620 308 617 307 616 303C615 299 609 290 607 290C604 290 604 291 604 301C604 311 603 311 598 305C593 299 590 298 588 301C587 302 586 304 586 305C586 308 594 323 597 327C602 332 603 332 610 329C618 326 628 323 637 323C647 322 649 321 655 313C658 309 658 309 662 308C665 308 667 308 669 308C671 307 671 307 672 310C672 311 673 314 674 315C675 316 675 318 674 319C672 322 674 323 684 324C692 324 694 325 694 326C694 327 693 328 691 329C682 331 678 332 677 334C677 337 678 338 681 338C685 338 688 339 688 340C688 340 686 342 683 342C678 344 677 346 680 348C681 349 687 350 693 351C707 353 721 356 721 358C722 359 719 359 710 360C708 360 708 361 708 364L708 368L693 368C678 368 678 368 677 369C677 372 680 374 684 374C686 374 689 375 692 375C697 377 711 384 718 388C726 393 743 410 743 412C743 414 741 414 738 413C737 412 732 411 728 411C720 410 717 411 717 414C717 415 720 420 723 426C728 437 728 437 729 450C730 457 730 464 731 467C731 469 731 471 730 471C729 471 725 466 724 462C723 460 722 457 721 455C719 453 717 448 715 445C712 439 709 436 706 437C705 438 705 441 706 444C707 446 706 446 704 448C702 449 701 451 701 452C701 453 703 458 708 467C710 471 712 476 712 478C714 482 714 482 712 481C711 481 709 478 707 475C691 454 680 442 677 442C674 443 673 445 675 448C675 450 677 453 678 455C682 464 680 466 674 459C667 450 660 450 655 458C653 463 652 463 649 460C646 456 645 456 639 461C636 463 634 465 634 465C633 464 637 454 638 452C638 452 640 448 641 444C644 435 644 419 642 416C640 414 639 411 640 409C640 409 642 408 644 407C646 406 648 405 649 403C651 400 651 399 649 396C645 388 632 380 620 378C613 377 602 378 600 380C597 382 598 385 604 394C607 399 610 405 612 408C614 412 614 413 612 417C610 423 611 429 616 435C619 439 621 440 624 437C625 436 627 436 628 436C631 438 627 454 623 455C622 455 621 454 620 453C620 451 617 449 615 448C611 446 610 445 610 441C609 435 608 434 603 432C600 431 597 428 596 426C594 424 593 423 591 423C589 423 588 424 588 428C588 434 587 437 586 437C586 437 584 435 582 432C578 425 576 425 576 433C576 438 575 439 572 439C568 439 567 441 567 444C567 447 566 448 562 445C561 444 559 444 556 444C553 445 552 445 547 441C540 436 537 434 534 435C531 436 528 441 528 445C528 450 529 451 550 464C560 471 561 472 570 480C585 491 587 492 589 487C590 483 588 478 583 472C581 469 579 466 579 466C579 464 584 463 595 463C605 463 606 463 608 466C611 469 615 476 616 481C617 483 618 484 619 484C619 485 627 485 635 484C643 483 653 483 657 484C669 485 685 492 685 497C685 498 684 498 680 498C674 497 670 499 670 502C670 504 672 508 674 512C685 534 686 535 689 544C692 553 692 553 689 554C684 554 684 556 686 561C688 566 687 569 684 566C684 565 679 559 674 554C668 548 663 542 662 538C656 528 647 516 645 516C641 518 642 525 648 537C649 541 653 549 656 556C659 562 662 568 662 569C663 571 663 574 662 574C662 574 661 573 660 573C659 572 658 571 656 571C653 570 651 573 650 583C649 588 648 593 647 593C646 595 644 591 644 584C642 573 636 559 631 558C630 558 628 558 627 559C625 561 626 564 631 587C633 601 631 608 628 597C627 594 624 588 623 585C620 579 619 578 617 578C615 578 614 579 613 583C611 591 609 596 608 598C606 599 606 598 607 589C607 582 607 579 606 578C604 574 601 576 598 582C596 586 594 589 594 589C592 589 592 585 593 579C594 572 594 568 591 568C588 568 586 572 582 582C581 586 579 590 579 590C577 592 576 589 576 580C576 568 574 566 569 574C568 575 566 577 565 577C564 577 564 576 564 567C565 556 566 553 576 540C587 526 594 512 590 512C587 512 585 512 583 514C580 517 579 517 576 512C570 504 561 495 559 495C555 496 555 500 560 506C567 516 568 520 568 527C568 532 567 535 565 537C561 542 559 542 558 538C556 530 552 530 544 538C537 545 536 548 542 553C546 558 546 560 541 560C537 560 536 562 538 570C540 577 540 580 538 580C537 580 535 577 532 570C530 565 523 558 521 558C519 558 517 562 517 573C516 589 513 591 512 577C511 569 509 558 505 548C501 537 498 537 494 545C493 548 492 551 492 553C492 554 492 556 491 557C490 558 490 558 488 556C486 553 485 553 482 557C481 559 480 559 479 558C479 558 478 553 477 547C476 536 475 535 472 535C470 536 464 547 464 551C464 554 462 558 461 558C460 558 459 555 459 553C458 547 457 547 453 547L449 548L449 544C448 542 447 538 446 537C445 535 444 533 444 532C444 529 447 519 450 514C452 510 452 507 450 507C448 507 447 508 442 515C437 521 435 522 435 519C435 518 437 513 440 508L444 498L444 484C444 474 445 470 446 469C446 469 447 470 447 471C448 474 452 478 454 478C454 478 459 475 464 471C478 460 486 456 497 453C513 449 515 448 517 443C521 435 522 420 519 420C517 420 508 425 499 431C496 432 494 434 493 434C488 434 500 419 509 413C522 405 528 391 522 383C519 379 520 378 525 378C529 378 532 376 537 371C541 366 546 366 552 369C565 375 572 374 577 366C580 362 580 360 581 352C581 344 582 343 583 343C584 343 586 345 588 347C589 349 590 351 591 351C593 351 594 347 593 341C592 334 590 330 582 314C573 297 570 291 568 290C565 289 546 287 538 287C527 288 524 292 530 299C558 337 560 340 561 343C561 345 561 345 558 346C553 348 545 345 537 339C534 336 533 336 532 337C530 338 529 342 531 342C532 343 532 344 532 346C532 348 532 348 529 348C525 348 524 349 524 356C524 359 524 360 522 360C521 360 519 359 517 357C515 356 513 355 511 355C507 356 506 360 506 376C506 384 505 392 505 394C505 396 504 396 501 396C498 396 497 396 496 398C495 400 492 401 490 399C489 397 485 398 480 402C476 407 473 407 473 403C473 398 471 395 468 395L464 394L464 383C464 375 464 369 466 362C469 347 469 343 464 344C462 345 456 354 456 357C456 357 454 360 451 362C445 367 443 366 445 360C446 358 447 354 448 351C448 348 449 344 450 343C450 341 451 338 452 335C452 329 451 327 447 328C446 329 444 331 441 338C437 345 436 347 433 348C428 349 426 353 426 360C426 372 430 385 440 401C442 406 450 414 454 416C460 419 461 421 462 430C463 436 463 440 462 441C461 443 461 443 461 440C460 439 459 436 458 433C457 431 456 429 456 428C456 427 454 424 452 421C447 414 443 414 443 422C443 425 441 424 437 419C435 416 432 413 430 412C427 411 427 411 425 413C423 416 422 415 428 434C432 449 433 457 431 457C430 457 427 452 424 446C416 430 410 423 406 425C404 427 405 430 408 439C413 452 415 460 415 464C415 466 415 470 416 473C417 480 414 480 409 471C404 462 401 458 398 458C396 458 396 458 396 464C396 468 396 470 395 470C394 470 392 468 390 465C387 458 384 454 381 455C380 456 380 457 380 463C381 466 382 470 383 471C383 473 384 474 384 475C384 476 386 480 388 484C390 488 392 493 392 495C393 497 394 499 395 501C396 504 396 508 393 508C393 508 391 507 390 506C387 502 384 502 383 506C383 507 381 510 379 512C378 514 376 517 375 518C374 519 373 520 370 520C366 520 365 519 364 516C363 515 362 514 360 514C358 514 356 513 355 512C354 510 352 509 351 509C349 509 339 516 339 517C339 517 342 522 346 527C358 541 367 557 367 563C367 567 366 567 362 562C359 559 358 558 356 558C354 558 354 559 354 562C354 566 356 578 358 582C359 583 359 585 358 585C357 586 357 586 357 585C355 580 349 570 347 569C344 567 343 570 343 580C344 591 343 593 341 591C341 590 340 589 340 588C340 587 337 584 336 584C334 584 332 587 332 590C332 594 331 594 328 591C326 588 324 589 322 596C320 602 318 603 317 598C314 589 310 578 308 576C307 575 307 575 305 576C304 577 303 580 302 594C300 604 299 612 299 613C297 615 296 612 295 600C294 585 292 579 289 577C287 576 287 576 284 578C283 580 281 581 281 580C280 580 280 577 280 573C280 563 278 560 272 563C269 564 269 564 266 561C264 559 263 556 262 552C261 545 259 543 256 545C255 546 254 547 253 547C252 547 251 543 251 541C252 538 250 535 248 535C246 535 245 536 243 539C239 546 239 551 244 561C248 570 249 571 260 585C271 600 271 600 275 606C282 618 283 620 283 622C283 624 280 622 275 616ZM86 228C74 226 61 221 51 214C35 204 21 189 12 173C9 167 -0 145 -0 142C0 139 4 142 10 149C23 162 34 170 48 175C65 182 82 184 100 180C121 176 134 169 148 156C168 138 176 105 169 73C165 51 156 32 146 19C145 18 142 14 139 10C135 5 132 1 133 1C133 -0 137 -0 137 1C138 1 140 2 142 3C148 3 162 10 170 17C188 29 203 49 214 74C216 80 219 99 219 111C219 125 217 142 213 153C201 192 168 222 131 229C119 230 99 230 86 228Z"/></svg>',   # palmetto + moon traced from Mike's logo (logo-schema.jpg)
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
