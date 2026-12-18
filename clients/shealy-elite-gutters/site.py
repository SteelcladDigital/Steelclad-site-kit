"""Shealy Elite Gutters — PROSPECT CONCEPT for Steelclad Site Kit (not a client yet).
Service-area business, no current website. Build: python3 build.py shealy-elite-gutters --preview

Facts come from their Google Business Profile, Angi and Facebook (Dec 4, 2026). Photos, logo,
social links and gutter styles added from their Facebook page on Dec 18, 2026. Anything not confirmed
there is listed in NOTES.md as "confirm with the owner" and is not stated as fact on the pages.
Mockup rules: concept banner on, demo form (never sends), no GTM/analytics, never set "launched"."""

# ---------------------------------------------------------------- PHOTOS
# Real job photos from the Shealy Elite Gutters Facebook page (pulled Dec 18, 2026). Captions only say
# what the photo shows or what the matching Facebook post says. Get the owner's OK before launch (NOTES.md).
def P(f, alt, caption="", w=1200, h=900): return {"file": "photos/" + f + ".webp", "alt": alt, "caption": caption, "w": w, "h": h}
PH = {
    "white_front": P("white-gutters-farmhouse-front", "White seamless gutters and downspouts on a new white farmhouse with a metal roof", "White seamless gutters on a new custom home"),
    "white_back":  P("white-gutters-farmhouse-back", "Back of a white board-and-batten farmhouse with white gutters and downspouts", "Same home, back side and screened porch", 1200, 974),
    "white_side":  P("white-gutters-farmhouse-side", "Side of a white farmhouse with white downspouts at each corner", "White downspouts placed at the corners"),
    "black_front": P("black-gutters-farmhouse-front", "Black seamless gutters and downspouts on a new white farmhouse with a wraparound porch", "Black seamless gutters on new construction", 1200, 730),
    "black_back":  P("black-gutters-back-porch", "Black gutters and downspouts on the back porch of a new farmhouse", "Black downspouts framing the back porch"),
    "black_side":  P("black-gutters-garage-side", "Black gutters along the roofline of a new two-story home with a two-car garage", "New construction, garage side"),
    "blue_back":   P("blue-home-back-porch", "White seamless gutters on the back of a blue single-story home", "White seamless gutters on a single-story home", 960, 720),
    "blue_front":  P("blue-home-front", "White gutters and downspout on a blue home in a Midlands neighborhood", "White gutters on a Midlands home", 960, 720),
    "tan_garage":  P("tan-home-garage", "White seamless gutters and downspouts on a tan two-story home", "New seamless gutters on a two-story home", 960, 720),
    "tan_corner":  P("tan-home-corner", "White downspout on the corner of a tan two-story home", "Clean lines on a two-story corner", 960, 720),
    "wooded":      P("wooded-home-brown-gutters", "Brown gutters and downspouts on a wooded two-story home with a garage", "Brown gutters to match a wooded home"),
    "wooded_dn":   P("wooded-home-downspout", "Brown downspout running down a tall two-story wall on a sloped lot", "A tall downspout on a sloped lot", 741, 990),
    "garage3":     P("three-car-garage-gutters", "Dark gutters on a green three-car garage with a metal roof", "Gutters on a detached three-car garage"),
    "green_dn":    P("green-home-downspout", "Dark gutter and downspout along the side of a green home", "Gutter and downspout down a narrow side yard"),
    "newbuild":    P("new-construction-black-gutters", "Black gutters going up on a new home with a black metal roof while construction wraps up", "Black gutters on a build still in progress", 960, 720),
    "guards":      P("gutter-cleaning-under-guards", "Gutter guards lifted off a gutter packed with shingle grit and debris, with an orange debris bucket on the roof", "Guards up, grit out: debris goes in the bucket", 741, 990),
    "metal_top":   P("metal-roof-seamless-gutter", "A seamless gutter running along the edge of a metal roof, seen from above", "Seamless gutter on a metal roof", 741, 990),
    "metal_bldg":  P("metal-building-gutters", "Dark gutters and downspouts on a tan metal building with a covered porch", "Gutters on a metal building", 741, 990),
    "metal_porch": P("metal-building-porch-gutters", "Dark gutters along the porch roof of a tan metal building", "Porch gutters on a metal building", 741, 990),
}

# ---------------------------------------------------------------- SERVICES
# From the GBP description ("seamless gutter installation, gutter replacement, gutter guards,
# downspouts, fascia metal, and drainage solutions for residential and new construction homes")
# plus cleaning/clog repair (Google reviews) and galvanized installs/repairs (Angi job list).
SERVICES = [
    {
        "slug": "seamless-gutter-installation",
        "name": "Seamless Gutter Installation",
        "short": "New and replacement seamless gutters for existing homes and new construction.",
        "icon": "home",
        "title": "Seamless Gutter Installation in Lexington, SC",
        "meta": "Seamless gutter installation and replacement in Lexington, Columbia and the Midlands. Locally owned, honest pricing, free estimates. (803) 606-2997",
        "h1": "Seamless Gutter Installation & Replacement in Lexington, SC",
        "lead": "Gutters formed to fit your house, with no seams along the run to leak or pull apart. We install on existing homes, replace worn-out systems and handle new construction across Lexington, Columbia and the Midlands.",
        "included_title": "What a new gutter system includes",
        "included": [
            ("A free estimate first", "We walk the roofline, look at where the water goes now and tell you what the house actually needs. No pressure to add extras."),
            ("Seamless runs", "Gutters are made in continuous lengths for your house, so there are far fewer joints to leak."),
            ("6\" K-style or half-round", "Six-inch K-style gutters for most homes, or half-round for a classic look. White and black are both popular. Ask about other colors."),
            ("Downspouts placed with a plan", "Downspouts go where they move water away from beds, walkways and the foundation, not just where they're easiest to hang."),
            ("Replacement and tear-off", "Old, sagging or leaking gutters come down and the new system goes up. We clean up before we leave."),
            ("New construction", "We work with builders and homeowners on new homes and shops, so the gutters are right from day one."),
        ],
        "signs_title": "Time for new gutters if…",
        "signs": [
            "Water pours over the edge or behind the gutter when it rains",
            "Seams drip, or sections sag and pull away from the fascia",
            "Your flower beds or mulch wash out after every storm",
            "You're building, or your house never had gutters",
        ],
        "faqs": [
            ("Do you give free estimates?", "Yes. Call or text (803) 606-2997 and we'll set up a time to look at your house and give you a price."),
            ("What's the difference between seamless and sectional gutters?", "Sectional gutters come in short pieces joined together, and every joint is a spot that can leak. Seamless gutters run in one piece along each side of the house, so there's much less to fail."),
            ("Do you install gutters on new construction?", "Yes. We install on new homes and new buildings as well as existing houses."),
            ("What gutter styles do you install?", "6-inch K-style seamless gutters, half-round gutters, gutter guards and downspouts. Black and white are both popular; ask about the color that suits your house."),
        ],
        "photos_title": "Recent installs", "photos": [PH["black_front"], PH["white_front"], PH["tan_garage"], PH["blue_back"], PH["metal_bldg"], PH["newbuild"]],
    },
    {
        "slug": "gutter-guards",
        "name": "Gutter Guards",
        "short": "Covers that keep pine straw and leaves out, so you clean gutters less often.",
        "icon": "shield",
        "title": "Gutter Guards in Lexington & Columbia, SC",
        "meta": "Gutter guard installation in Lexington, Columbia and the Midlands. Keep pine straw and leaves out of your gutters. Free estimates: (803) 606-2997",
        "h1": "Gutter Guards for Lexington & Midlands Homes",
        "lead": "Midlands houses sit under pines and oaks, and that means pine straw, leaves and seed pods in the gutters every season. Gutter guards keep most of it out so water keeps moving and you're not on a ladder every few months.",
        "included_title": "How we handle gutter guards",
        "included": [
            ("Clean first", "Guards go on clean gutters. We clear out what's in there before anything gets covered."),
            ("Check what's underneath", "We look at the gutters and downspouts while we're up there, because a guard on a leaking gutter just hides the problem."),
            ("Honest recommendation", "If your trees and roof make guards worth it, we'll say so. If they don't, we'll say that too."),
            ("Fitted to your roofline", "Guards installed to match your gutters and roof so they stay put."),
        ],
        "signs_title": "Guards are worth a look if…",
        "signs": [
            "You have pines or oaks over the roof",
            "Your gutters overflow again a few months after a cleaning",
            "You'd rather not climb a ladder (or pay someone) several times a year",
            "Downspouts keep clogging at the elbows",
        ],
        "faqs": [
            ("Do gutter guards mean I never clean my gutters again?", "No guard is zero-maintenance, but a good one cuts cleanings way down. We'll tell you what to expect for your trees and roof."),
            ("Can you put guards on my existing gutters?", "Usually, yes, as long as the gutters are in good shape. We check that first."),
        ],
        "photos_title": "Guards up close", "photos": [PH["guards"], PH["metal_top"]],
    },
    {
        "slug": "gutter-cleaning-repair",
        "name": "Gutter Cleaning & Repairs",
        "short": "Hand cleaning, clog removal and fixes for leaks, sags and loose sections.",
        "icon": "wrench",
        "title": "Gutter Cleaning & Repair in Lexington, SC",
        "meta": "Gutter cleaning, downspout clog removal and gutter repair in Lexington, Columbia and the Midlands. You see what comes out. Call (803) 606-2997",
        "h1": "Gutter Cleaning & Gutter Repair in Lexington, SC",
        "lead": "We clean gutters by hand and collect the debris in a bucket, so you can see exactly what came out. Clogged downspouts and elbows get cleared, and small problems get pointed out (and often fixed) while we're up there.",
        "included_title": "What a gutter cleaning includes",
        "included": [
            ("Cleaned by hand", "Leaves, pine straw and gunk scooped out of every run, not just blown around."),
            ("Debris you can see", "It goes in a bucket, not your yard, so you can see how much was in there."),
            ("Downspouts and elbows cleared", "We find the clog, even when that means taking an elbow off to get it out."),
            ("Leaks and loose sections", "Dripping seams, sagging runs and pulled-away hangers repaired."),
            ("Straight answers", "If a repair will do, you get a repair. You only get quoted for work the house needs."),
        ],
        "signs_title": "Call us if you notice",
        "signs": [
            "Water spilling over the top of the gutter in a normal rain",
            "A downspout that barely trickles, or not at all",
            "Plants growing out of your gutters",
            "Drips at the corners or seams, or a section starting to sag",
        ],
        "faqs": [
            ("How often should gutters be cleaned in the Midlands?", "Most homes under trees need it at least twice a year, typically late spring after pollen and pine straw, and late fall after the leaves drop. Houses under heavy pines may need it more."),
            ("Can you clear a clogged downspout?", "Yes. Clogged downspouts and elbows are some of the most common calls we get, and we clear them as part of the cleaning."),
            ("Why does shingle grit matter?", "Built-up debris and shingle grit clog drainage, hold moisture against the gutter and shorten its life. Regular cleaning and a look at the system while we're up there help avoid costly repairs or replacement."),
        ],
        "photos_title": "What comes out of a gutter", "photos": [PH["guards"]],
    },
    {
        "slug": "downspouts-drainage",
        "name": "Downspouts & Drainage",
        "short": "Move roof water away from beds, walkways and your foundation.",
        "icon": "drop",
        "title": "Downspouts & Yard Drainage in Lexington, SC",
        "meta": "Downspout installation and drainage solutions in Lexington and Columbia, SC. Stop washed-out flower beds and water at the foundation. (803) 606-2997",
        "h1": "Downspouts & Drainage Solutions in Lexington, SC",
        "lead": "Gutters only do half the job. The other half is getting that water somewhere it won't wash out your flower beds, pool at the foundation or flood a walkway. That's where downspouts and drainage come in.",
        "included_title": "Drainage work we do",
        "included": [
            ("Downspout placement", "Adding or moving downspouts so water leaves the roof where it should."),
            ("Extensions and runoff", "Carrying water away from the house instead of dumping it next to the foundation."),
            ("Fixing washouts", "Solving the reason a bed, slope or walkway keeps washing out when it rains."),
            ("Clog-prone spots", "Larger or better-placed downspouts where heavy debris keeps clogging the old ones."),
        ],
        "signs_title": "Signs of a drainage problem",
        "signs": [
            "Mulch and soil wash out of your beds every storm",
            "Puddles stand along the foundation after rain",
            "Erosion lines or bare ruts under the downspouts",
            "Water in a crawl space or garage after heavy rain",
        ],
        "faqs": [
            ("Can gutters stop my flower beds from washing out?", "Often, yes. Getting the roof water into gutters and out through well-placed downspouts is usually the fix. We'll look at where the water is going now and show you the plan."),
        ],
        "photos_title": "Downspouts that move water", "photos": [PH["white_side"], PH["green_dn"], PH["wooded_dn"]],
    },
    {
        "slug": "fascia-metal",
        "name": "Fascia Metal",
        "short": "Metal fascia wrap that protects the boards your gutters hang on.",
        "icon": "layers",
        "title": "Fascia Metal & Fascia Wrap in Lexington, SC",
        "meta": "Fascia metal and fascia wrap in Lexington, Columbia and the Midlands. Protect the boards behind your gutters from rot. Free estimates: (803) 606-2997",
        "h1": "Fascia Metal in Lexington & the Midlands",
        "lead": "Your gutters hang on the fascia, the board that runs along the edge of the roof. When water gets behind the gutter, that board rots. Fascia metal wraps and protects it, and gives the roofline a clean, finished look.",
        "included_title": "How fascia work fits in",
        "included": [
            ("Check the boards", "We look at the fascia when we're quoting gutters, so rot doesn't get hidden behind new metal."),
            ("Wrap with metal", "Fascia metal covers the wood so rain and gutter overflow can't soak in."),
            ("Done with your gutters", "Fascia and gutters in one visit means one crew, one schedule and one clean finished edge."),
        ],
        "signs_title": "Your fascia may need attention if…",
        "signs": [
            "Paint is peeling or the wood looks dark and soft",
            "Gutters are pulling away because the board behind them is weak",
            "You're replacing gutters anyway and want the edge protected",
        ],
        "faqs": [
            ("Do I need fascia metal with new gutters?", "Not always. If the boards are sound, we'll say so. If they're starting to go, wrapping them while the gutters are off is the easiest time to do it."),
        ],
        "photos_title": "Clean rooflines", "photos": [PH["black_side"], PH["wooded"]],
    },
]

# ---------------------------------------------------------------- AREAS
# GBP: "serving Lexington, Columbia, and the surrounding Midlands". Only those two get pages until
# the owner confirms which other towns he works in (see NOTES.md). Copy is local and distinct per page.
AREAS = [
    {
        "slug": "gutters-lexington-sc", "city": "Lexington", "county": "Lexington County",
        "zips": "29072, 29073",
        "intro": "Lexington is home base for Shealy Elite Gutters. From older neighborhoods near downtown to new subdivisions out toward Red Bank and Lake Murray, most jobs are a short drive away, which makes estimates and follow-ups easy to schedule.",
        "local": [
            ("Pine straw season", "Lexington's pines drop straw and cones into gutters all year, with heavy loads in spring and fall. Gutter guards and regular cleanings keep downspouts from packing solid."),
            ("New construction", "Lexington keeps building. New homes and shops need gutters and downspouts planned around the lot's grading, and we install on new construction."),
            ("Summer downpours", "Afternoon thunderstorms can dump a lot of water in a short time. Properly sized gutters and well-placed downspouts keep that water off the foundation and out of your beds."),
        ],
        "faqs": [
            ("Do you install gutters in Lexington, SC?", "Yes. Lexington is home base. Call or text (803) 606-2997 for a free estimate."),
        ],
    },
    {
        "slug": "gutters-columbia-sc", "city": "Columbia", "county": "Richland County",
        "zips": "",
        "intro": "Shealy Elite Gutters serves Columbia homeowners from our Lexington base. A lot of Columbia houses sit under big hardwoods and have gutter systems that have been patched more than once, and those are exactly the jobs where an honest answer about repair versus replacement matters.",
        "local": [
            ("Mature trees, full gutters", "Leafy, established neighborhoods mean gutters and downspouts fill up fast in the fall. Cleaning, clog removal and guards keep the water moving."),
            ("Older systems", "Sectional gutters with leaking joints are common on older homes. When it's time to replace, seamless runs cut down on the places water can get out."),
            ("Fascia under old gutters", "Years of overflow can soften the boards behind the gutters. We check the fascia when we quote, and can wrap it in metal."),
        ],
        "faqs": [
            ("Do you work in Columbia, SC?", "Yes. We serve Columbia and the surrounding Midlands from Lexington. Call or text to set up a free estimate."),
        ],
    },
]

# ---------------------------------------------------------------- REVIEWS
# Real reviews only, quoted word for word. Google: GBP (15 reviews, 5.0). Angi: 4 reviews, 5.0, July 2026.
# Names shown as the reviewer shows them (first name + initial where a full name is public).
REVIEWS = [
    ("Debra C.", "Google review", "This young man was wonderful. His quote was very very reasonable and his workmanship was great. He was very professional. Showed up on time and even provided a couple small fixes for us. Definitely someone we would hire again and again."),
    ("D'Ann T.", "Google review", "The standout for me is his honest approach and professionalism. If you are looking for quality, only having work quoted and completed that is needed and necessary, and being totally satisfied with the results we give our highest recommendation to Shealy Elite Gutters."),
    ("DDnSC", "Google review", "I am so glad to have 'found' Shealy Elite Gutters! Jerryd was on time, worked efficiently and had to remove one of my gutter 'elbows' to find a clog...an empty Red Bull can!! A leftover from a recent roofing job! LOL Great pricing and pleasant to deal with. Will definitely call Jerryd again!! Highly recommended!"),
    ("Matthew C.", "Google review", "Had a lot of water washing out my flower beds when it rained. They were able to install gutters and keep it from washing out my flower beds. Did great work at a great price."),
    ("Leanne G.", "Angi review", "Jerryd at Shealy Elite Gutters is great to work with. His attention to every detail sets him apart. He is honest, reliable, and works in a timely manner. I highly recommend his services!"),
    ("Barbara W.", "Google review", "Impressed. Very good service and price. Nice to work with. Good communication"),
]

GENERAL_FAQS = [
    ("Do you offer free estimates?", "Yes. Call or text (803) 606-2997 and we'll set up a time to look at your house and give you a price."),
    ("Can I text you?", "Yes. Text (803) 606-2997 with your address and what's going on, and photos if you have them."),
    ("What areas do you serve?", "Lexington, Columbia and the surrounding Midlands of South Carolina."),
    ("What are your hours?", "Monday through Friday 7 AM to 7 PM, Saturday 11 AM to 5 PM, and Sunday 12:30 to 4:30 PM."),
    ("Do you only quote work that's needed?", "Yes. If a repair will fix it, you get a repair quote. Reviewers mention it often, and it's how we want to work."),
]

CONFIG = {
  # PROSPECT MOCKUP: shown on every page. Remove if Shealy Elite Gutters signs.
  "concept_banner": "Concept preview prepared by Steelclad Digital for Shealy Elite Gutters. Not the official website, and the form does not send.",
  "business": {
    "name": "Shealy Elite Gutters", "legal_name": "Shealy Elite Gutters, LLC",
    "domain": "https://shealyelitegutters.com",          # PLACEHOLDER: no domain yet (see NOTES.md)
    "phone": "(803) 606-2997", "tel": "+18036062997",
    "schema_type": ["LocalBusiness", "HomeAndConstructionBusiness"],
    "description": "Locally owned and operated seamless gutter company in Lexington, SC: seamless gutter installation and replacement, gutter guards, cleaning and repairs, downspouts, fascia metal and drainage for homes and new construction across Lexington, Columbia and the Midlands.",
    "address": {"locality": "Lexington", "region": "SC"},   # service-area business: GBP shows no street; Angi lists 114 Cheshire Rd (confirm before publishing it)
    "geo": (33.9815, -81.2362),
    "hours": [(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "07:00", "19:00"), (["Saturday"], "11:00", "17:00"), (["Sunday"], "12:30", "16:30")],
    "hours_text": "Mon–Fri 7 AM–7 PM · Sat 11–5 · Sun 12:30–4:30",
    "counties": ["Lexington County, SC", "Richland County, SC"],
    "knows_about": ["Seamless gutters", "Gutter guards", "Gutter cleaning", "Downspouts", "Fascia metal", "Residential drainage"],
    "social": {"facebook": "https://www.facebook.com/p/Shealy-Elite-Gutters-61592803334729/",
               "instagram": "https://www.instagram.com/shealyelitegutters",
               "tiktok": "https://www.tiktok.com/@shealyelitegutters"},   # all three linked from their Facebook intro
  },
  "theme": {
    # Navy + green taken from the colors of the Shealy Elite Gutters logo (Facebook/GBP).
    "colors": {"primary": "#14305a", "primary_deep": "#0c1f3d", "secondary": "#2f8a46", "secondary_deep": "#1f6633",
               "secondary_wash": "#e8f3eb", "accent": "#f0b43c", "accent_text": "#0c1f3d", "surface": "#f4f6f3"},
    "fonts": {"display": "archivo", "body": "inter"},
    "radius": "soft", "heading_case": "none", "divider": "angle", "texture": "lines", "hero_layout": "image",
    "header": "light",   # white header so their full-color logo reads
  },
  # Their logo from the Facebook profile picture, rearranged side by side for the header (mark + wordmark).
  # Ask the owner for the original file before launch.
  "logo": {"type": "image", "file": "logo.png", "footer_file": "logo-footer.png", "schema_file": "logo-light-bg.png", "width": 236, "height": 52},
  "favicon_svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#14305a"/><path d="M5 19 16 8l11 11" stroke="#fff" stroke-width="2.6" fill="none" stroke-linejoin="round"/><path d="M6 23c6-4 14-4 20 0" stroke="#2f8a46" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>',
  # No form connection and no analytics on purpose: this is a pitch mockup (demo form never sends).
  "integrations": {
    "google_reviews_url": "https://www.google.com/maps?cid=17763157242725495417",   # their GBP (ludocid from Google search)
  },
  "labels": {
    "cta": "Free Estimate", "cta_short": "Free Estimate", "cta_long": "Get a Free Estimate",
    "phone_prefix": "Call or text",
    "topbar_promise": "Locally owned in Lexington, SC. Open evenings and weekends.",
    "footer_blurb": "Locally owned and operated seamless gutter company in Lexington, SC, serving Lexington, Columbia and the surrounding Midlands.",
    "footer_services_title": "Services",
    "reviews_title": "What Midlands homeowners say about Shealy Elite Gutters",
    "cta_band_title": "Water going where it shouldn't?",
    "cta_band_text": "Call or text for a free estimate. We'll look at the house, tell you what it actually needs and give you an honest price.",
    "aside_title": "Get a free estimate", "aside_text": "Call or text. Evenings until 7 on weekdays, and we're open weekends too.",
    "aside_badges": "✓ Locally owned · ✓ Free estimates · ✓ 5.0 on Google",
  },
  "home": {
    "title": "Seamless Gutters in Lexington, SC | Shealy Elite Gutters",
    "meta": "Seamless gutters, gutter guards, cleaning and repairs in Lexington, Columbia and the Midlands. Locally owned, 5.0 on Google, free estimates. (803) 606-2997",
    "eyebrow": "Locally owned in Lexington, SC",
    "h1": "Seamless gutters in Lexington, SC, done right and priced <em>honestly</em>",
    "lead": "Seamless gutter installation, gutter guards, cleaning, repairs, downspouts and fascia metal for homes and new construction across Lexington, Columbia and the Midlands. You only get quoted for the work your house needs.",
    "secondary_cta": ("See our services", "services"),
    "proof": ["5.0 stars on Google", "Free estimates", "Open evenings & weekends"],
    "hero_image": "photos/hero-farmhouse-front.webp",
    "hero_image_alt": "White seamless gutters and downspouts on a new farmhouse installed by Shealy Elite Gutters",
    "gallery": {"eyebrow": "Our work", "title": "Recent gutter jobs around the Midlands",
                "lead": "Real photos from real jobs: new construction, custom homes and neighborhood houses.",
                "photos": [PH["black_front"], PH["white_front"], PH["tan_garage"], PH["guards"], PH["blue_back"], PH["garage3"]]},
    # Built from what reviewers describe (Jessie H., DDnSC, D'Ann T., Debra C. on Google).
    "hero_card": {"label": "What reviewers mention", "title": "What you get on a Shealy Elite Gutters visit", "sub": "Straight from our Google reviews",
                  "checks": ["Shows up on time", "Debris collected in a bucket you can see", "Clogged downspouts and elbows cleared", "Small fixes pointed out", "Only needed work quoted", "Fair, reasonable pricing"]},
    "trust": [("home", "Locally Owned", "Lexington, SC"), ("star", "5.0 on Google", "15 reviews"),
              ("doc", "Free Estimates", "Call or text"), ("clock", "Evenings & Weekends", "Open 7 days")],
    "why": {"eyebrow": "Why homeowners call us back",
            "quote_html": "A gutter company that shows up, does it right and <em>doesn't upsell you</em>.",
            "body": "That's the pattern in our reviews, and it's the whole idea. The person who quotes your job cares about doing it well, because the next job comes from you telling a neighbor.",
            "items": [("search", "Only what's needed.", "If a repair fixes it, you get a repair quote, not a sales pitch for a whole new system."),
                      ("check", "You see the work.", "Cleanings go into a bucket so you can see what came out of your gutters."),
                      ("clock", "Hours that fit your week.", "Weekdays until 7 PM, plus Saturday and Sunday afternoons."),
                      ("phone", "Call or text.", "Send a text with your address and a photo and we'll take it from there.")]},
    "cards": {"eyebrow": "Built for Midlands houses", "title": "What your gutters are up against in Lexington & Columbia",
              "lead": "The same few things clog, overflow and rot gutters around here every year.",
              "items": [("leaf", "Pine straw & leaves", "Pines and oaks fill gutters and pack downspout elbows solid. Guards and regular cleanings keep the water moving.", ("Gutter guards", "services/gutter-guards")),
                        ("drop", "Summer downpours", "Heavy afternoon storms overflow undersized or clogged gutters and wash out beds and slopes.", ("Downspouts & drainage", "services/downspouts-drainage")),
                        ("layers", "Rotting fascia", "Years of overflow soak the boards behind your gutters. Fascia metal protects them.", ("Fascia metal", "services/fascia-metal")),
                        ("home", "Leaky old seams", "Sectional gutters leak at every joint as they age. Seamless runs cut out most of those joints.", ("Seamless gutters", "services/seamless-gutter-installation"))]},
    "steps": {"eyebrow": "How it works", "title": "From first text to finished gutters",
              "items": [("Call or text", "(803) 606-2997. Tell us what's going on; photos help."),
                        ("Free estimate", "We look at the roofline, the gutters and where the water goes, then give you a price."),
                        ("The work", "Installed, cleaned or repaired, with the mess cleaned up before we leave."),
                        ("Water where it belongs", "Off the roof, away from the house, and out of your flower beds.")]},
    "order": ["trust", "services", "gallery", "why", "reviews", "cards", "steps", "areas", "faq", "cta"],
  },
  "services_hub": {"slug": "services", "nav_label": "Services", "title": "Gutter Services in Lexington & Columbia, SC",
    "meta": "Seamless gutter installation, gutter guards, cleaning and repairs, downspouts, drainage and fascia metal in Lexington, Columbia and the Midlands.",
    "h1": "Gutter Services in Lexington &amp; Columbia, SC",
    "lead": "Seamless gutters, guards, cleaning, repairs, downspouts, drainage and fascia metal, from one locally owned Lexington company.",
    "home_title": "Gutter services for Midlands homes", "home_lead": "Existing homes and new construction, from a one-downspout clog to a full seamless system."},
  "services": SERVICES,
  "areas": {
    "enabled": True, "hub_slug": "service-areas", "nav_label": "Service Areas", "link_prefix": "Gutters",
    "hub_title": "Gutter Service Areas: Lexington, Columbia & Midlands", "hub_meta": "Shealy Elite Gutters serves Lexington, Columbia and the surrounding Midlands of South Carolina. Free estimates: call or text (803) 606-2997.",
    "hub_h1": "Gutter Service in Lexington, Columbia &amp; the Midlands", "hub_lead": "Based in Lexington and serving Columbia and the surrounding Midlands of South Carolina.",
    "home_title": "Serving Lexington, Columbia & the Midlands",
    "groups": [{"name": "Lexington County", "note": "Home base", "slugs": ["gutters-lexington-sc"]},
               {"name": "Richland County", "note": "Columbia & nearby", "slugs": ["gutters-columbia-sc"]}],
    "footer_slugs": ["gutters-lexington-sc", "gutters-columbia-sc"],
    "footer_note": "Plus the surrounding Midlands.",
    "outside_note": "Somewhere else in the Midlands? Call or text and ask.",
    "service_where_text": "We serve homeowners and builders across the Midlands, including",
    "page_title": "Seamless Gutters in {city}, {region}",
    "page_meta": "Seamless gutters, gutter guards, cleaning and repairs in {city}, {region}. Locally owned, free estimates. Call or text (803) 606-2997.",
    "page_h1": "Seamless Gutters &amp; Gutter Service in {city}, {region}",
    "local_title": "Gutters in {city}: what we see here", "aside_title": "Gutter service in {city}",
    "shared_faqs": [("How much do gutters cost in {city}?", "It depends on the length of the roofline, the number of stories, downspouts and whether you want guards. We give free estimates, so you'll have a real number for your house.")],
    "pages": AREAS,
  },
  "about": {"title": "About Shealy Elite Gutters | Lexington, SC",
    "meta": "Shealy Elite Gutters is a locally owned and operated seamless gutter company in Lexington, SC, known for honest quotes and careful work.",
    "h1": "Locally Owned Gutter Company in Lexington, SC", "lead": "Shealy Elite Gutters, LLC is a locally owned and operated seamless gutter company serving Lexington, Columbia and the surrounding Midlands of South Carolina.",
    "story_title": "Dependable service, honest pricing",
    # From the GBP description and Angi "About us" (the owner's own words), lightly trimmed. Owner bio to come (NOTES.md).
    "story_html": "<p>We specialize in seamless gutter installation, gutter replacement, gutter guards, downspouts, fascia metal and drainage solutions for residential and new construction homes.</p><p>We take pride in dependable service, honest pricing and craftsmanship that protects your home for years to come. Our goal is excellent workmanship and complete customer satisfaction from the start of a project to the finish, and we work and communicate with every customer in a professional manner.</p><p>Our reputation is built on service, safety and quality, regardless of how large or small the job.</p>",
    "photos_title": "Some of our recent work", "photos": [PH["white_back"], PH["black_back"], PH["wooded"]],
    "list_title": "What you can count on",
    "list": ["Free estimates", "Only the work your house needs gets quoted", "Debris collected, not left in your yard", "Open weekday evenings and weekends", "Call or text (803) 606-2997", "5.0 stars on Google and Angi"]},
  "contact": {"title": "Free Gutter Estimate in Lexington, SC",
    "meta": "Request a free gutter estimate from Shealy Elite Gutters in Lexington, Columbia or the Midlands. Call or text (803) 606-2997.",
    "h1": "Get a Free Gutter Estimate", "lead": "Tell us about your house and what's going on with your gutters. Faster? Call or text (803) 606-2997.",
    "selects": [("What do you need?", ["", "New or replacement gutters", "Gutter guards", "Cleaning or clog removal", "Repair", "Downspouts or drainage", "Fascia metal", "Not sure"])],
    "select_names": {"What do you need?": "service"},
    "message_label": "Anything we should know? (address, number of stories, what you're seeing when it rains)",
    "submit": "Request my free estimate", "note": "We'll call or text to set up a time. No pressure.",
    "success": "Thanks! We got your request and will call or text you shortly.",
    "next_steps": ["We call or text to pick a time", "We look at your gutters and roofline", "You get an honest price"]},
  "thank_you": {"title": "Thank you", "h1": "Thanks, we got your request.", "lead": "We'll call or text you shortly to set up your free estimate.", "text": "Need us sooner?"},
  "gallery_page": {"slug": "our-work", "nav_label": "Our Work", "in_nav": True,
    "title": "Our Work: Seamless Gutter Photos | Shealy Elite Gutters",
    "meta": "Photos of seamless gutters, downspouts and gutter guards installed by Shealy Elite Gutters in Lexington, Columbia and the Midlands.",
    "h1": "Our Work", "lead": "New construction, custom homes, metal buildings and everyday Midlands houses. Every photo is a Shealy Elite Gutters job.",
    "photos": [PH[k] for k in ["black_front", "black_back", "black_side", "white_front", "white_back", "white_side", "newbuild",
                               "tan_garage", "tan_corner", "blue_back", "blue_front", "wooded", "wooded_dn", "garage3", "green_dn",
                               "metal_bldg", "metal_top", "guards"]],
    "cta_title": "Want your house to look this good when it rains?", "cta_text": "Call or text (803) 606-2997 for a free estimate."},
  "reviews": REVIEWS,
  "reviews_display": "carousel",
  "faqs": GENERAL_FAQS,
  "legal_pages": [("privacypolicy", "Privacy Policy")],
  "redirects": [],
}
