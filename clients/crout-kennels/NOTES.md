# Crout Kennels: prospect concept notes (Dec 15, 2026)

Status: **pitch mockup, not a client.** Branch `prospect/crout-kennels`. No Cloudflare project, not launched, demo form, no analytics, concept banner on every page.

## Facts gathered (sources)
- **Good Dog profile** (main source): https://www.gooddog.com/breeders/crout-kennels-south-carolina
  - Breeder Susan C. (Susan & Billy Crout per breeders.net), Gilbert, SC 29054. Good Dog member since 2023, "responds within a few hours", 100% recommend, 2 verified owner stories (Mike M. Dec 2026, David R. Mar 2025; quoted word for word on the site).
  - Started 13 years ago with a miniature Dachshund, Gracey; moved to Labs as the Dachshunds retired. "Successfully bred, and whelped two litters" of Labs (text may predate the current litter).
  - Avidog "Your Litter A-Z" course; ENS, Early Scent Introduction, potty box conditioning, socialization. Puppies born and raised in the home; breeding dogs live there; a "Puppy House" mentioned in updates.
  - Health testing: hips, elbows (OFA etc.), CAER eyes registered with OFA, PRA-prcd, EIC, CNM; Cami also lists Stargardt and HUU among broader panels.
  - Price: $500 deposit + $1,700–$2,000 before pickup (+ taxes/fees) = $2,200–$2,500. Klarna. Includes AKC registration, health guarantee, vet exam, first vaccines, deworming, microchip, starter kit, blanket with litter scent.
  - **Deposit conflict:** Good Dog's summary says "refundable", Susan's own note says "non-refundable, but may be transferred to another litter". Site uses Susan's wording. Confirm.
  - Dogs: Cami (~60 lb, born in their home, next litter), Birdie (current litter is her last; retiring with them), Romie (6+ yrs). Sire "Buoy" named in the litter title only.
  - Current litter: Buoy × Birdie, 11 puppies, all reserved, home Dec 22, 2026.
  - Pickup: Gilbert; meet options Columbia (airport) and Raleigh, NC listed.
- **Facebook:** https://www.facebook.com/CroutKennels. Bio: "We breed AKC Labrador Retrievers in Gilbert, SC". Not viewable logged out, so follower count, photos and posting frequency weren't checked.
- **Google Business Profile: none found.** Maps search for "Crout Kennels Gilbert SC" returns other kennels.
- breeders.net lists "Crout Kennels, Susan & Billy Crout, Gilbert SC 29054" under **Dachshunds** (old listing).

## Canonical NAP (proposed)
Crout Kennels · Gilbert, SC 29054 (home-based, street hidden) · no public phone yet. Site uses Facebook Messenger (m.me/CroutKennels) as the contact link until there's a phone or email.

## Citation clean-up
1. Create and verify a Google Business Profile (category to test: "Dog breeder"), service-area style with the address hidden.
2. Update breeders.net (still lists Dachshunds); add the website once live.
3. Good Dog profile: add the website link when live; fix the refundable/non-refundable deposit wording.
4. AKC Marketplace listing (not found; worth adding if eligible).
5. Facebook: add website, consistent name, phone if Susan wants one public.

## Competitors (Google Maps, Dec 15, 2026)
"labrador puppies near Lexington SC" / "labrador breeder Columbia SC": Cedar Creek Retrievers (4.8, 64), Santy Labradors (4.7, 95), Home of Labradors (5.0, 66), Dry Pond Kennel (5.0, 20), Greenbriar Plantation (5.0, 20), Tillman Hill (5.0, 17), Red Barn (5.0, 15), Silver Labradors in the South (4.5, 8), Moonlight Kennels (5.0, 3). All have GBPs and websites. Crout Kennels doesn't appear.
"whelping service Columbia SC": **no breeder or whelping service appears at all** (vets and animal orgs only). The closest one found in SC is a canine midwife in Spartanburg County. This is an open lane.

## AI answer check
Not run in ChatGPT/Perplexity for this mockup. Web lists that AI tools cite for "Lab breeders in SC" are Dogster, welovedoodles and Good Dog city pages; Crout Kennels appears only in Good Dog's pages. Run the full BrightLocal prompt set if they sign.

## Design brief (patterns from top breeder sites and Good Dog's best profiles)
- Lead with the litter status (current/upcoming litter card in the hero), because that's the first thing buyers look for.
- Make health testing explicit and named (each test with a plain-English line), not "health tested".
- Show "how we raise them" as a visible process (ENS, ESI, potty box, socialization).
- Spell out price, deposit and what's included; most local competitors don't.
- Clear 4-step path: inquire → get to know us → reserve → pickup.
- Warm, home-raised feel: pine green with chocolate and Lab-yellow, serif display type.

## Confirm with Susan before launch
- Phone and/or email to publish (owner said leave off for now).
- **Whelping service for other breeders:** does she offer it? Breeds, when the dam arrives, length of stay, vet/emergency/C-section plan, pricing, contract. Page is written as "ask us" with no terms until confirmed.
- Health guarantee length and terms (Good Dog doesn't show them).
- Deposit refundable or not.
- Pickup age (site says "about 8 weeks", based on 7-week-old pups going home Dec 22) and meet-up/transport options.
- Sire info (Buoy: owned or outside stud?), Romie's status, Cami litter timing.
- LLC or legal name; domain (croutkennels.com is a placeholder; check availability, buy in her name).
- Permission to quote the two Good Dog owner stories.

## Photos (none on the preview: their photo host is blocked from our build workspace)
Get full-size originals from Susan: each mom (standing, head shot), the sire, litters at several ages, whelping box/nursery, puppy house, ENS/handling, puppies with kids (with parents' OK), pickup-day families (with permission). Prefer landscape for heroes.

## Logo
Text wordmark placeholder. Paw favicon is generic.

## Kit changes on this branch (not on main)
- `concept_banner` (ported from the Shealy prospect branch).
- `business.reach` {href, text}: contact link for a business with no public phone or email.
- `service_cards` uses `grid-4` when there are exactly 4 services (avoids a 3+1 orphan).
