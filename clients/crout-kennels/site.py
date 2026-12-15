"""Crout Kennels — PROSPECT CONCEPT for Steelclad Site Kit (not a client yet).
AKC Labrador Retriever breeder, home-based in Gilbert, SC (Lexington County). No current website.
Build: python3 build.py crout-kennels --preview

Facts come from their Good Dog breeder profile and Facebook page (Dec 15, 2026). Anything not
confirmed there (whelping-service terms, guarantee length, phone, domain) is listed in NOTES.md
as "confirm with Susan" and is not stated as fact on the pages.
Mockup rules: concept banner on, demo form (never sends), no GTM/analytics, never set "launched"."""

FB = "https://www.facebook.com/CroutKennels"
GOODDOG = "https://www.gooddog.com/breeders/crout-kennels-south-carolina"

# ---------------------------------------------------------------- SERVICES (money pages)
SERVICES = [
    {
        "slug": "akc-labrador-puppies-sc",
        "name": "AKC Labrador Puppies",
        "short": "Black, chocolate and yellow AKC Labs, born and raised in our Gilbert home.",
        "icon": "heart",
        "title": "AKC Labrador Puppies in South Carolina",
        "meta": "AKC Labrador Retriever puppies from health-screened parents, born and raised in our Gilbert, SC home. Black, chocolate and yellow. $500 deposit.",
        "h1": "AKC Labrador Retriever Puppies in Gilbert, SC",
        "lead": "Our Lab puppies are AKC registered, come from parents with genetic health screenings, and are born and raised inside our home in Gilbert, South Carolina. Puppies are $2,200 to $2,500, with a $500 deposit to reserve.",
        "included_title": "What comes home with your puppy",
        "included": [
            ("AKC registration", "Every puppy is registered with the American Kennel Club."),
            ("Vet exam, first shots and deworming", "Your puppy sees our vet before going home and leaves with their first round of vaccines, deworming and vet records."),
            ("Microchip", "Microchipped before pickup."),
            ("Health guarantee", "A written health guarantee is part of every puppy's price."),
            ("A head start on potty training", "Puppies are raised with a potty box, so they've started learning where to go."),
            ("Starter kit and a blanket that smells like home", "Food, treats, toys, and a blanket with mom's and the littermates' scent for the first nights."),
        ],
        "signs_title": "How reserving a puppy works",
        "signs": [
            ("Apply.", "Tell us about your family, your home and what you're looking for in a Lab."),
            ("Talk with Susan.", "Message, call or video chat so we can get to know each other."),
            ("Reserve with a $500 deposit.", "The balance of $1,700 to $2,000 is due before pickup, plus taxes and fees. Payment plans are available through Klarna."),
            ("Follow along.", "Photo and video updates as your puppy grows, then pickup in Gilbert at about 8 weeks."),
        ],
        "faqs": [
            ("How much is a Crout Kennels Lab puppy?", "Puppies are $2,200 to $2,500: a $500 deposit to reserve, then the remaining $1,700 to $2,000 before pickup, plus applicable taxes and fees. AKC registration, vet exam, first shots, microchip and the health guarantee are included."),
            ("Is the deposit refundable?", "Deposits are non-refundable, but they can be transferred to another litter if the timing or match doesn't work out."),
            ("What colors do you have?", "Black, chocolate and yellow. The colors in each litter depend on the parents, so ask about the litter you're interested in."),
            ("When do puppies go home?", "Puppies go home at about 8 weeks old. Our current litter goes home on December 22, 2026."),
            ("Where do we pick up our puppy?", "Pickup is in Gilbert, SC, near Lexington and Columbia. We can also talk about meeting options, including Columbia for families flying in."),
        ],
    },
    {
        "slug": "labrador-health-testing",
        "name": "Health-Tested Parents",
        "short": "Hips, elbows, eyes and DNA tests on our breeding Labs before any litter.",
        "icon": "shield",
        "title": "Health-Tested Labrador Parents | Crout Kennels",
        "meta": "Our breeding Labs are screened for hips, elbows and eyes, plus DNA tests for PRA-prcd, EIC and CNM, before we plan a litter. Gilbert, SC.",
        "h1": "Health Testing for Our Labrador Retrievers",
        "lead": "Healthy puppies start with healthy parents. Before we plan a litter, our Labs are screened for the problems that run in the breed: hips, elbows, eyes, and inherited diseases found by DNA testing.",
        "included_title": "What our breeding dogs are screened for",
        "included": [
            ("Hips", "Screened for hip dysplasia, the joint problem Labs are best known for."),
            ("Elbows", "Elbow dysplasia screening, recognized by OFA and other registries."),
            ("Eyes", "An eye exam by a veterinary ophthalmologist (CAER), registered with OFA."),
            ("PRA-prcd", "A DNA test for progressive retinal atrophy, an inherited cause of blindness."),
            ("Exercise Induced Collapse (EIC)", "A DNA test for the condition that can make an active Lab collapse after hard exercise."),
            ("Centronuclear Myopathy (CNM)", "A DNA test for an inherited muscle disease seen in Labs."),
        ],
        "signs_title": "Why it matters to you",
        "signs": [
            "Fewer surprises: the most common inherited Lab problems are checked before a breeding, not after",
            "Some of our dogs carry even broader DNA panels, including Stargardt disease and hyperuricosuria (HUU)",
            "Ask us for any parent's results; we're glad to share them",
        ],
        "faqs": [
            ("What health testing do your Labs have?", "Our breeding Labs are screened for hip and elbow dysplasia and have a CAER eye exam registered with OFA. They are also DNA tested for PRA-prcd, Exercise Induced Collapse (EIC) and Centronuclear Myopathy (CNM). Some have broader DNA panels too."),
            ("Can I see the parents' results?", "Yes. Ask about the litter you're interested in and we'll share the parents' test results."),
            ("Does health testing guarantee a healthy puppy?", "No breeder can promise that, but testing the parents greatly lowers the odds of the inherited problems Labs are known for. Every puppy also comes with a written health guarantee."),
        ],
    },
    {
        "slug": "home-whelping-puppy-raising",
        "name": "Whelped & Raised at Home",
        "short": "Born in our house, with Early Neurological Stimulation, scent work and potty box training.",
        "icon": "home",
        "title": "Home-Whelped Lab Puppies in Gilbert, SC",
        "meta": "Our Lab litters are whelped and raised inside our Gilbert, SC home with Early Neurological Stimulation, scent introduction, potty box training and daily socialization.",
        "h1": "Whelped and Raised in Our Home",
        "lead": "Our litters are born inside our house, not in a barn or a kennel building. From the whelping box on, puppies are part of everyday family life, and Susan follows the Avidog \"Your Litter A-Z\" approach she trained in.",
        "included_title": "What our puppies go through before they go home",
        "included": [
            ("Whelping at home", "Our girls deliver in our home, with Susan there to watch over mom and newborns."),
            ("Early Neurological Stimulation", "Short, gentle daily exercises in the first weeks, used by many top breeders to help puppies handle stress."),
            ("Early Scent Introduction", "New smells, one a day, to build curious, confident noses."),
            ("Potty box conditioning", "Puppies learn to use a separate potty area early, which gives you a head start on house training."),
            ("Socialization", "Household sounds, car rides, new surfaces and textures, children, other dogs and daily handling."),
            ("A puppy house as they grow", "As litters get bigger and busier, they move to our puppy house for more room to play."),
        ],
        "signs_title": "What that means once your puppy is home",
        "signs": [
            "Household noise like the vacuum and the dishwasher isn't new",
            "A start on potty habits from the very first weeks",
            "Puppies used to being handled, which makes vet visits and grooming easier",
        ],
        "faqs": [
            ("Where are your puppies raised?", "In our home in Gilbert, SC. Our breeding dogs live with us too. As puppies grow they also spend time in our puppy house, which gives them more room to play."),
            ("What is Early Neurological Stimulation?", "It's a set of short, gentle handling exercises done once a day during a puppy's first weeks, such as holding the puppy in different positions for a few seconds. Breeders use it to help puppies build resilience to stress."),
            ("What training have you had as a breeder?", "Susan completed Avidog's \"Your Litter A-Z\" online breeding course, which covers whelping, newborn care and raising a litter."),
        ],
    },
    {
        "slug": "whelping-services-sc",
        "name": "Whelping Help for Breeders",
        "short": "Planning a litter? Ask about having your girl whelp with us in Gilbert.",
        "icon": "users",
        "title": "Whelping Services for Breeders in SC | Crout Kennels",
        "meta": "Planning a litter in the Midlands? Ask Crout Kennels about whelping and early puppy care for your dam in our Gilbert, SC home. Message us to talk it through.",
        "h1": "Whelping Help for Breeders in South Carolina",
        "lead": "Whelping a litter means weeks of round-the-clock attention. If you're planning a litter and don't have the space, time or experience to whelp it at home, talk with us about having your girl whelp in our Gilbert home.",
        "included_title": "What we bring to your litter",
        "included": [
            ("Hands-on whelping experience", "Years of Dachshund litters and our own Lab litters, all whelped in our house."),
            ("Formal training", "Susan completed Avidog's \"Your Litter A-Z\" course on whelping and raising a litter."),
            ("The same care our own puppies get", "Early Neurological Stimulation, scent introduction and handling from the first days."),
            ("Updates for you", "Photos and videos so you can watch your litter grow."),
        ],
        "signs_title": "Questions we'll work out together",
        "signs": [
            "When your girl arrives before her due date, and when she and the litter go home",
            "Who your vet is, and how we handle an emergency or a C-section",
            "Feeding, supplements and deworming for mom and puppies",
            "What it costs for your litter's size and length of stay",
        ],
        "faqs": [
            ("Do you whelp litters for other breeders?", "We're glad to talk about it. Message us with your girl's breed, her due date and what you need, and we'll tell you whether we're a good fit."),
            ("What breeds do you work with?", "Labrador Retrievers are our program, and we've whelped many Dachshund litters too. Ask about your breed."),
            ("How much does whelping help cost?", "It depends on how long your girl stays and the size of the litter. Message us with the details and we'll give you a clear price before anything is planned."),
        ],
    },
]

# ---------------------------------------------------------------- REVIEWS
# Verified owner stories on Good Dog, quoted word for word (Dec 15, 2026). Good Dog: 100% recommend, 2 stories.
REVIEWS = [
    ("Mike M.", "Good Dog verified owner, Dec 2026", "It's been great working with Susan on our new puppy, the updates on all of her puppies have been extremely exciting looking at watching our pup grow. We like the knowledge that she has as a breeder we learned a lot from Susan and will benefit for our dogs life."),
    ("David R.", "Good Dog verified owner, Mar 2025", "Susan was so responsive and knowledgeable about our breed. You can tell Crout kennels knows exactly what they're doing and care about their animals. She provided constant updates on the status of our dog, Dozer, and sent pictures and videos. In addition, she provided viable information for the continued health and care of Dozer."),
]

GENERAL_FAQS = [
    ("Are Crout Kennels puppies AKC registered?", "Yes. Every puppy is AKC registered, and our breeding Labs have genetic health screenings before any litter is planned."),
    ("How much does a puppy cost?", "Puppies are $2,200 to $2,500. A $500 deposit reserves your puppy, and the remaining $1,700 to $2,000 is due before pickup, plus taxes and fees. Klarna payment plans are available."),
    ("Do you have puppies available now?", "Our December 2026 litter from Buoy and Birdie is fully reserved and goes home December 22. Cami's litter is next. Message us to get on the list."),
    ("Where are you located?", "We're in Gilbert, SC, in Lexington County, about 30 minutes from Columbia. Pickup is in Gilbert, and we can talk about meeting options for families coming from farther away."),
    ("How do I reach you?", "Message us on Facebook or send an inquiry through our Good Dog profile. Susan usually answers within a few hours."),
]

CONFIG = {
  # PROSPECT MOCKUP: shown on every page. Remove if Crout Kennels signs.
  "concept_banner": "Concept preview prepared by Steelclad Digital for Crout Kennels. Not the official website, and the form does not send.",
  "business": {
    "name": "Crout Kennels", "legal_name": "Crout Kennels",   # confirm whether there's an LLC (NOTES.md)
    "domain": "https://croutkennels.com",          # PLACEHOLDER: no domain yet (see NOTES.md)
    # No public phone or email yet (owner's call). Visitors are sent to Facebook Messenger instead.
    "reach": {"href": "https://m.me/CroutKennels", "text": "Message us on Facebook"},
    "schema_type": "LocalBusiness",
    "description": "Crout Kennels is a home-based breeder of AKC Labrador Retrievers in Gilbert, SC. Puppies come from parents with hip, elbow, eye and DNA health screenings and are whelped and raised in the family's home.",
    "address": {"locality": "Gilbert", "region": "SC", "zip": "29054"},   # home-based: street never published
    "geo": (33.9246, -81.3940),
    "hours_text": "Replies within a few hours",
    "counties": ["Lexington County, SC"],
    "knows_about": ["Labrador Retriever", "AKC Labrador puppies", "Whelping", "Early Neurological Stimulation", "Canine health testing"],
    "founder": "Susan Crout",
    "social": {"facebook": FB, "gooddog": GOODDOG},
  },
  "theme": {
    # Pine green with Lab-coat tones (chocolate and yellow). No brand colors exist yet.
    "colors": {"primary": "#24402f", "primary_deep": "#16291d", "secondary": "#a8692e", "secondary_deep": "#7f4c1d",
               "secondary_wash": "#f6eee2", "accent": "#e8b84a", "accent_text": "#16291d", "surface": "#faf6ef",
               "ink": "#1f2a22", "muted": "#55604f"},
    "fonts": {"display": "fraunces", "body": "nunito-sans"},
    "radius": "round", "heading_case": "none", "divider": "wave", "texture": "ripples", "hero_layout": "card",
  },
  # Text wordmark until the owner has a logo.
  "logo": {"type": "text", "lines": ["Crout Kennels", "AKC Labrador Retrievers"]},
  "favicon_svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#24402f"/><g fill="#e8b84a"><ellipse cx="16" cy="20" rx="5.5" ry="4.5"/><circle cx="9" cy="13" r="2.4"/><circle cx="13.5" cy="9" r="2.4"/><circle cx="18.5" cy="9" r="2.4"/><circle cx="23" cy="13" r="2.4"/></g></svg>',
  # No form connection and no analytics on purpose: this is a pitch mockup (demo form never sends).
  "integrations": {},
  "labels": {
    "cta": "Puppy Inquiry", "cta_short": "Inquire", "cta_long": "Ask About a Puppy",
    "phone_prefix": "Reach Susan:",
    "reach_verb": "Message",
    "alt_cta": ("Meet our Labs", "our-labs"),
    "mbar_second_href": GOODDOG, "mbar_second_label": "Good Dog", "mbar_second_icon": "badge",
    "topbar_promise": "Home-raised AKC Labs in Gilbert, SC",
    "footer_blurb": "Home-based breeder of AKC Labrador Retrievers in Gilbert, SC. Health-screened parents, puppies whelped and raised in our home.",
    "footer_services_title": "Puppies & Whelping",
    "reviews_title": "What puppy families say about Susan",
    "cta_band_title": "Looking for your next Lab?",
    "cta_band_text": "Tell us about your family and what you're hoping for. We'll let you know about upcoming litters and answer every question along the way.",
    "aside_title": "Ask about a puppy", "aside_text": "Susan usually replies within a few hours.",
    "aside_badges": "✓ AKC registered · ✓ Health-screened parents · ✓ Raised in our home",
  },
  "home": {
    "title": "AKC Labrador Puppies in SC | Crout Kennels, Gilbert",
    "meta": "Home-raised AKC Labrador Retriever puppies in Gilbert, SC, near Lexington and Columbia. Health-screened parents, Early Neurological Stimulation, black, chocolate and yellow.",
    "eyebrow": "Gilbert, SC · near Lexington & Columbia",
    "h1": "AKC Labrador puppies, born and raised <em>in our home</em>",
    "lead": "Crout Kennels breeds AKC Labrador Retrievers in Gilbert, South Carolina. Our puppies come from health-screened parents, are whelped in our house, and grow up as part of the family until they join yours.",
    "secondary_cta": ("Meet our Labs", "our-labs"),
    "proof": ["AKC registered", "Health-screened parents", "100% recommend on Good Dog"],
    "hero_card": {"label": "Litter update · Dec 2026", "title": "Buoy × Birdie: 11 puppies, all reserved", "sub": "Going home December 22. Cami's litter is next.",
                  "checks": ["AKC registration", "Vet exam, first shots, deworming", "Microchip", "Written health guarantee", "Potty box head start", "Starter kit + a blanket from mom"]},
    "trust": [("badge", "AKC Registered", "Every puppy"), ("shield", "Health-Screened", "Hips, elbows, eyes, DNA"),
              ("home", "Raised at Home", "Gilbert, SC"), ("star", "100% Recommend", "Good Dog verified owners")],
    "why": {"eyebrow": "Why families choose Crout Kennels",
            "quote_html": "Our puppies are a daily part of <em>everything we do</em> until they're ready for their forever families.",
            "body": "It started 13 years ago with Gracey, our daughter's miniature Dachshund, and one litter so others could have a dog as special as she was. Many Dachshund litters later, our program is all about Labs, and every litter still grows up under our roof.",
            "items": [("shield", "Health first.", "Parents are screened for hips, elbows, eyes and Lab-specific DNA diseases before any breeding."),
                      ("home", "Raised in the house.", "Puppies hear the vacuum, the dishwasher and the family long before they hear yours."),
                      ("sparkle", "A real head start.", "Early Neurological Stimulation, scent introduction and potty box training from the first weeks."),
                      ("chat", "Updates all the way.", "Photos and videos so you can watch your puppy grow before pickup.")]},
    "cards": {"eyebrow": "How we raise a litter", "title": "From the whelping box to your front door",
              "lead": "What happens in the eight weeks before your puppy comes home.",
              "items": [("heart", "Born at home", "Our girls whelp in our house, with Susan watching over mom and the newborns.", ("Whelped at home", "services/home-whelping-puppy-raising")),
                        ("sparkle", "Early stimulation", "Gentle daily exercises and new scents in the first weeks build calm, confident puppies.", ("Our puppy program", "services/home-whelping-puppy-raising")),
                        ("shield", "Health-tested parents", "Hips, elbows, eyes, PRA-prcd, EIC and CNM, checked before the litter is planned.", ("Health testing", "services/labrador-health-testing")),
                        ("check", "Ready for home", "Vet exam, first shots, microchip and a potty-box head start before pickup.", ("What's included", "services/akc-labrador-puppies-sc"))]},
    "steps": {"eyebrow": "How it works", "title": "Bringing home a Crout Kennels Lab",
              "items": [("Inquire", "Message us or apply through Good Dog. Tell us about your family and home."),
                        ("Get to know us", "Talk with Susan by message, phone or video and ask anything."),
                        ("Reserve", "A $500 deposit holds your spot in an upcoming litter."),
                        ("Pickup day", "Meet your puppy in Gilbert at about 8 weeks, with records, starter kit and a blanket from mom.")]},
    "order": ["trust", "services", "why", "cards", "reviews", "steps", "faq", "cta"],
  },
  "services_hub": {"slug": "services", "nav_label": "Puppies & Whelping", "title": "Lab Puppies & Whelping in Gilbert, SC",
    "meta": "AKC Labrador puppies from health-tested parents, raised at home in Gilbert, SC, plus whelping help for breeders planning a litter.",
    "h1": "Lab Puppies &amp; Whelping in Gilbert, SC",
    "lead": "AKC Labrador puppies from health-screened parents, whelped and raised in our home, and whelping help for breeders who are planning a litter.",
    "home_title": "Puppies, health and whelping", "home_lead": "Everything about how our Labs are bred, born and raised."},
  "services": SERVICES,
  "custom_pages": [{
    "slug": "our-labs", "nav_label": "Our Labs",
    "title": "Meet Our Labs & Litters | Crout Kennels",
    "meta": "Meet the Labrador Retrievers behind Crout Kennels in Gilbert, SC: Cami, Birdie and Romie, plus our current and upcoming litters.",
    "h1": "Meet Our Labs",
    "lead": "Our breeding dogs live with us in our home in Gilbert. Here are the girls behind our litters, and where things stand right now.",
    "sections": [
        {"eyebrow": "Our girls", "title": "The moms", "cards": [
            ("heart", "Cami", "Bred and born right here in our home. About 60 pounds, playful, and great with other dogs. Mom of our next litter.", []),
            ("heart", "Birdie", "Active, loves the water, and gets along with dogs and people alike. Her December 2026 litter is her last, and she's staying with us in retirement.", []),
            ("heart", "Romie", "A sweet girl over six years old with health screenings including CNM and EIC.", []),
        ]},
        {"eyebrow": "Litters", "title": "Current and upcoming litters", "bg": "sand",
         "lead": "Updated December 2026.",
         "list": ["<b>Buoy × Birdie:</b> 11 puppies, all reserved. Going home December 22, 2026.",
                  "<b>Cami's litter:</b> next up. Message us to be notified when it's confirmed.",
                  "Colors in each litter depend on the parents: black, chocolate and yellow."]},
    ],
    "faqs": [("Can I be notified about the next litter?", "Yes. Message us on Facebook or send an inquiry, and we'll let you know as soon as Cami's litter is confirmed."),
             ("Can we meet the parents?", "Ask us. Our dogs live in our home, and we're happy to talk about the parents of any litter you're interested in.")],
    "cta_title": "Want a puppy from an upcoming litter?", "cta_text": "Send an inquiry and we'll keep you posted.",
  }],
  "about": {"title": "About Crout Kennels | Lab Breeder in Gilbert, SC",
    "meta": "Crout Kennels is Susan Crout's home-based AKC Labrador Retriever program in Gilbert, SC. It began 13 years ago with a Dachshund named Gracey.",
    "h1": "About Crout Kennels", "lead": "Crout Kennels is a small, home-based breeder of AKC Labrador Retrievers in Gilbert, South Carolina, run by Susan Crout and family.",
    "story_title": "It started with Gracey",
    "story_html": "<p>Our breeding journey began with a miniature Dachshund named Gracey, who was our daughter's best friend. She wanted to breed her just one time, so that others could have a dog just as special as Gracey was. That was 13 years and many Dachshund litters ago.</p><p>As our Dachshunds retired, we made the move to Labrador Retrievers. Every one of our litters is whelped in our home, and the puppies become part of the family until they're ready to go home with theirs.</p><p>Susan completed Avidog's \"Your Litter A-Z\" breeding course, and our puppies go through Early Neurological Stimulation, Early Scent Introduction, potty box conditioning and daily socialization. Our breeding dogs live with us, and their parents' genetic health screenings come before any litter is planned.</p>",
    "list_title": "What you can count on",
    "list": ["AKC registered puppies", "Health-screened parents", "Born and raised in our home", "Regular photo and video updates", "Answers within a few hours", "100% recommend from verified Good Dog owners"]},
  "contact": {"title": "Lab Puppy Inquiry | Crout Kennels, Gilbert SC",
    "meta": "Ask about an AKC Labrador puppy or whelping help from Crout Kennels in Gilbert, SC. Message us on Facebook or send an inquiry.",
    "h1": "Ask About a Puppy", "lead": "Tell us a little about your family and what you're looking for. Prefer Facebook? Message us there, or apply through our Good Dog profile.",
    "selects": [("I'm interested in", ["", "A puppy from an upcoming litter", "Whelping help for my dog", "Something else"]),
                ("Color preference", ["", "Black", "Chocolate", "Yellow", "No preference"])],
    "select_names": {"I'm interested in": "interest", "Color preference": "color"},
    "message_label": "Tell us about your home, family and other pets (for whelping: breed and due date)",
    "submit": "Send my inquiry", "note": "Susan usually replies within a few hours.",
    "success": "Thanks! Susan will be in touch soon.",
    "next_steps": ["Susan reads your inquiry and replies", "We get to know each other", "Reserve with a $500 deposit"]},
  "thank_you": {"title": "Thank you", "h1": "Thanks, we got your inquiry.", "lead": "Susan will reply soon, usually within a few hours.", "text": "Want to say hi sooner?"},
  "reviews": REVIEWS,
  "faqs": GENERAL_FAQS,
  "legal_pages": [("privacypolicy", "Privacy Policy")],
  "redirects": [],
}
