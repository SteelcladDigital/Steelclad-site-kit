# Palmetto Pool Solutions: client notes

Owner: Mike Brazell · Lexington, SC · (803) 394-0765 · palmettopoolsolutions@gmail.com
Build: `python3 build.py palmetto-pool` → `dist/palmetto-pool` · Preview: `python3 build.py palmetto-pool --preview`
Status (Nov 27, 2026): **LIVE, without the maintenance plans.** `launched: True`, merged to `main`.

## What changed in the Nov 19 refresh

- **Forms → Web3Forms.** The access key `e088f1a2-…-3e348ce9e112` was created with palmettopoolsolutions@gmail.com, so leads go straight to Mike. Successful sends go to `/thank-you/` (noindex). The form has an optional SMS-consent checkbox to match his existing SMS terms.
- **Tracking → GTM-K3752MP5** in Mike's own Tag Manager account, on every page.
  - Verified in a headless test: a successful submit pushes `{event: "generate_lead", form_name, lead_source}` to the dataLayer.
  - It fires only after Web3Forms confirms the send. The page waits for GTM's eventCallback (1.5 s cap) before going to the thank-you page.
  - Failed sends push nothing and show "please call or text".
- **GHL removed.** There's no GHL form, chat or tracking script, and no GHL comments in the HTML. The kit now drops all GHL hooks in Web3Forms mode.
- **Blog migrated.** All 8 posts carry their full text at their exact `/post/<slug>` URLs (draft flags removed).
  - Links inside the posts pointed at URLs that 404 on the old site (`/weekly-pool-maintenance`, `/pump-filter-services`, `/green-to-clean`, `/contact`). They now point at the real pages, and those old paths 301 too.
  - Light fixes only: one typo ("At Palmetto Pool Solutions, CPO certified" → "we're CPO certified"), H4s changed to H2s, and the repeated sign-off kept.
  - The authors match the live site (Mike on 4 posts, "Palmetto Pool Solutions" on 3, plus the new salt post).
  - Post images were not carried over (the old ones are GHL-hosted). Add real photos via `image:` when available.
- **Category URLs kept** as real pages at `/posts/category/<slug>` (5 categories). `/posts/author/*` 301s to `/about/` and `/posts/tag/*` to `/blog/`.
- **Legal pages done** in `legal/`:
  - Terms: migrated from the live page. The SMS section was kept and tied to the new consent checkbox, and the email link was fixed (it pointed at contact@).
  - Accessibility: migrated, with the known limitations updated.
  - Privacy: rewritten for the new stack (Web3Forms, Google Tag Manager/Analytics, Cloudflare), keeping the SMS no-sharing clause. **Mike should read all three.**
- **Real logo** (white knockout cut from his JPG) on a header in his exact logo navy, `#1b227d`. The SVG redraw is gone.
- **Real photo of Mike** (parade float) in the hero chip, the homepage owner story, the About page and the share image (`og-image.jpg`).

## Launch (Nov 27, 2026)

- Cloudflare Pages project `palmetto-pool`: production branch switched from `palmetto-refresh-nov-2026` to **`main`** on Nov 27, 2026.

- **Mike approved the design and asked for every mention of the maintenance plans to come off the live site.**
  - `tiers.enabled` is now `False`. That removes the plans page, the nav link, the home plans section and plan finder, the contact form's plan dropdown, the city-page plan blurb and the OfferCatalog schema.
  - Copy that named Balance / Full Service / Full Service Plus was reworded to "weekly service" (Forest Acres page, salt cell FAQ, the general FAQ, the calendar CTA, the saltwater post and the privacy policy).
  - `/pool-maintenance-plans` sends a **302** (temporary) redirect to the Weekly Pool Maintenance page, so the URL can come back.
  - Mike's own Terms still say "depending on your plan (as communicated)". That's his service-agreement wording, left as-is.
- **The with-plans version is saved for Mike's review in a month or two:**
  - claude.ai preview: https://claude.ai/artifact/SN41gG8s4ShRn4bv4HGm9C
  - git branch `palmetto-plans-preview` (frozen; `launched` is False there, so it's noindexed). Cloudflare Pages builds a branch preview for it at `palmetto-plans-preview.<project>.pages.dev`.
  - **To bring the plans back:** set `tiers.enabled` back to `True`, restore `"tiers"` and `"quiz"` in `home.order`, revert the copy changes (see the diff from `palmetto-plans-preview`), and remove the 302.

## Search Console: soft 404 cleanup (Nov 30, 2026)

- GSC's Page indexing report showed **22 "Soft 404"** URLs (first detected Oct 5). Every one was last crawled Sep 24 – Nov 2, so on the **old GHL site**, which answered missing pages with a 200.
- 10 were already handled by the new build (`/contact` is a real page; 9 old root-level service URLs already 301).
- **12 redirects added** for the rest:
  - `/services/*2` duplicates (weekly, pump-filter, equipment-upgrades, liner)
  - `/green-to-clean-pool-recovery` → the `/services/` page
  - `/blog/pool-closing-october-lexington-sc` and `/posts/pool-service-guide` → their `/post/` URLs
  - the old `/blog042026` folder: categories mapped to the matching `/posts/category/` page, `author/*` → `/about/`, anything else → `/blog/`
- **"Page with redirect" (14 URLs) checked the same day.** That status is expected for old URLs. But 4 of them were redirects on the GHL site that would now 404: old `/posts/<slug>` and `/blog/<slug>` post URLs, and `/post/palmettopoolsolutions.com/contact` (a broken relative link). `site.py` now builds `/posts/<slug>` and `/blog/<slug>` → `/post/<slug>/` for **every** post from `posts/*.md`, so new posts are covered automatically. No Validate Fix is needed for "Page with redirect".
- **"Duplicate without user-selected canonical" (11 URLs).** Mostly old `/posts/tag/*` pages, which already 301 to `/blog/`. Two old category URLs with capitals (`/posts/category/Lexington-SC-pool-care`, `/posts/category/Lexington-SC`) were 404ing, so they and the other old category slugs now 301 to the matching lowercase page. Cloudflare redirect matching is case-sensitive (tested: `/HOME` doesn't hit the `/home` rule), so these can't loop.
- **"Crawled - currently not indexed" (22 URLs).** Not an error. Most were crawled Nov 27–28, right after launch (posts, category pages, Forest Acres, privacy). They're indexable (canonical, robots and sitemap all checked), so give Google a few weeks. The rest are non-pages (`sitemap.xml`, `blog/rss.xml`) or old-site URLs that now redirect. Added `/blog042026/category/pool-maintenance-tips` and `…/Lexington-SC-pool-care` → matching category pages (they had fallen through to `/blog/`).
- **"Duplicate, Google chose different canonical than user" (5 posts + accessibility).** Leftover from the old slash-less URLs. Site is clean (every internal link and og:url uses the trailing-slash version; slash-less 301s). URL Inspection on Nov 30 showed `/post/pool-service-guide/` already indexed with Google-selected = user-declared. Report data was from 11/26.
- **Client update sent to Mike (draft Nov 30):** plain-language summary of the cleanup, no action needed from him.
- Next: after deploy, spot-check in URL Inspection (live test), then **Validate Fix** on the Soft 404 issue. Redirected URLs moving to "Page with redirect" is expected.

## Decisions from Steelclad (Nov 19, 2026)

- **No GHL anywhere.** Each page's HTML has no GHL scripts, forms, chat, comments or links. The built site.js no longer ships the GHL native-form handler (kit now strips it unless `form_mode` is `native`). The only outside hosts in the HTML are Web3Forms, Google Tag Manager, Mike's Google review link, Facebook, Instagram and schema.org. Every old GHL-era URL is kept or 301-redirected, so nothing breaks.
- **(803) 394-0765 is Mike's own number.** Nothing needs porting.
- **Google reviews link:** https://g.page/r/CSSJuhDXidrPEBM/review. The button reads "Read or leave a review on Google", because that link opens his reviews with the write-a-review box.
- **Plans stay, with no prices.** Mike does not want prices on the website. Watch his reaction to having the plans themselves on the site; they can be removed.
- **Meet the team: spring 2027.** `about.team` is ready when names and photos come in.
- **Service area = all of Lexington County, plus Richland routes.**
  - New city pages for Gilbert (29054) and Batesburg-Leesville (29006, 29070), each with its own local copy.
  - The Lexington County box also lists Swansea, Pelion, Gaston, Pine Ridge, South Congaree, Springdale, Summit, Red Bank, Oak Grove and Seven Oaks, "and every other community in Lexington County". These are in the schema areaServed too, but they have no pages, to avoid thin doorway pages.
  - Add a page for any of them later if Mike has real work or local detail there.
- **Door hanger:** now matches Mike's real hanger.
  - The hero card mirrors its checklist, service comments and "date of next service". The old example "readings" (chlorine/pH numbers) were removed, since the real hanger doesn't record them.
  - Every "your readings" claim on the site was corrected.
  - The real hanger image is on the Weekly Pool Maintenance page.

## Before launch: still open

0. **Photo wanted from Mike:** a phone photo of a real, filled-out door hanger on a customer's door or gate, with handwritten comments and checked boxes. It would replace the example card as the home hero picture (real proof no chain can fake). Until then, the card links to the real hanger on the Weekly page.
1. **Reviews from other towns:** all three real reviews are from Lexington. Ask Columbia, Irmo, Chapin and Gilbert customers for Google reviews (his review link makes it easy), then add them to `REVIEWS` with their town.
2. **Plan names and inclusions** (Balance / Full Service / Full Service Plus) are still a proposal for Mike to react to.
3. **A formal guarantee?** Only if Mike wants one. Today the site uses his real promises only.
4. **One factual check in a migrated post:** the October closing post says cracked return lines are "a five-to-six figure surprise". That's likely high.
5. **City facts:** Mike should sanity-check the neighborhood and local mentions on the 10 city pages, especially the new Gilbert (Peach Festival, well water) and Batesburg-Leesville pages.
6. **Legal pages:** Mike reads Privacy, Terms and Accessibility.
7. **GTM setup** (per the GTM + GA4 doc): GA4 tag, a `generate_lead` GA4 event tag, phone-click tag, Preview test on pages.dev, publish. Mark `generate_lead` and `phone_click` as key events.
8. **Web3Forms:** one test lead from the pages.dev preview, and mark the sender as safe in his Gmail. (The claude.ai preview can't send forms; its host blocks outside requests.)

## Design brief: national polish, local heart (Nov 19, 2026)

**Benchmarks reviewed:**
- National brands: ASP – America's Swimming Pool Co. (its homepage is behind a bot check, so its location and maintenance-plan pages were reviewed), Poolwerx, and Pool Scouts.
- Top-rated independents: Endless Blue Pools (Round Rock/Austin, TX), The Pool Police (Austin, TX), The Good Pool Company (Scottsdale, AZ), Aqua Burst Pools (Orlando, FL), Aquatec Pool Service (Tampa, FL) and Diamond Pool Service (San Diego, CA), reviewed through their sites and directory listings.

| National pattern | How the franchises do it | How Palmetto does it (made local) |
|---|---|---|
| Proof in the first screen | Pool Scouts: a "thousands of 5-star reviews" banner; independents: rating and licence chips | Eyebrow "Family-owned in Lexington County, SC". The proof line leads with "Serving Lexington & Richland counties", and the trust bar opens with "Family-Owned · Lexington County". No made-up review counts. |
| Named plans plus a comparison | Poolwerx Gold/Silver/Bronze; ASP maintenance plans | Three plans with a comparison table and plan-finder quiz, still built only from services Mike already sells, with one flat monthly rate after a free evaluation. |
| Visit reports | ASP's app-based digital reports; Pool Scouts' post-service reports | Mike's paper **door hanger** is the hero visual (labeled "Example"), with Midlands notes like "pine pollen heavy this week". It's personal, not an app. |
| Guarantee and promise block | Scout Guarantee, Algae-Free Guarantee, "no contract, satisfaction guaranteed" | His real promises, in his own voice: we answer our phone, callback within the hour, same route day, a door hanger every visit. A formal guarantee is held for Mike's approval (item 6). |
| Real technicians, not stock | Franchises show generic smiling families and techs; the best independents put the owner in the hero | A **hero owner chip** (Mike's photo, "Mike Brazell, owner · CPO certified · Lifelong Lexington County resident"), plus a **homepage owner story** in Mike's own words, with his photo and signature. No stock photography anywhere. |
| Reviews tied to a place | Poolwerx tags each review with its franchise location | Each review carries the customer's town ("Lexington, SC"); the heading is "What our Lexington County neighbors are saying". More towns as real reviews come in. |
| "Find a location near you" | ZIP locator, location-swap pages | **Not used.** There's one service area, shown as the two real counties (Lexington is the home base) and 8 city pages with distinct local copy. |
| Seasonal and expert content | Poolwerx winter promos and tips | A "Built for Midlands pools" row on the homepage (pine pollen, summer thunderstorms, "Famously Hot" August, a long swim season), linking to the Pool Care Calendar and Mike's own posts. |
| One-tap call or book | Phone in the header, sticky request button | The topbar reads "Family-owned in Lexington County. We answer our phone…". There's a phone in the header, a sticky Call / Text / Free Evaluation bar on mobile, and a 3-field form with plan and pool type. |

**Look:** everything comes from Palmetto's own brand: the logo navy `#1b227d` (header, footer, hero), pool teal for links and icons, and a warm gold for buttons. Oswald matches the condensed capitals of his logo. Nothing was copied from any benchmark's layout, wording, photos or branding.

**Avoided on purpose:** stock "happy family" photos, "America's #1" style claims, 1-800 numbers, ZIP locators, franchise/careers blocks and doorway "near me" pages.

**Later upgrades (need Mike's photos):** a truck photo in the hero or trust bar, a "Meet the family" row on the home page (`about.team` can feed it), and before/after green-pool pairs on the Green to Clean page.

## Kit additions (generic, any client)

- `home.hero_owner`: an owner chip under the hero (photo, name, one line).
- `home.owner`: an owner-story section on the home page (photo with caption, story, signature, two buttons). Add `"owner"` to `home.order`.
- `home.cards`: an icon-card row, each card optionally linking to a page. Add `"cards"` to `home.order`.
- `about.team`: "Meet the team" cards (photo or initials, name, role, bio).
- Web3Forms mode emits no GHL comments or hooks, and the GHL native-form JS is stripped from site.js unless `form_mode` is `native`.
- `areas.groups[].also`: towns served without their own page (shown in the county box and added to areaServed).
- `integrations.google_reviews_label`: button text for the Google reviews link.
- `photos[].contain`: a photo shown whole, not cropped (documents, tall images).
- **Compact footer is now the kit default for every client:** a few plain town names, "All service areas" and an optional `areas.footer_note`. `areas.footer_slugs` picks the towns. There's no more "Pool Service <City>, SC" link for every city page.
- The `generate_lead` push uses GTM's `eventCallback` before going to the thank-you page.

## Old site vs. new site

| | Current GHL site | New build |
|---|---|---|
| Structured data | Meta tag only; no JSON-LD | JSON-LD on every page: LocalBusiness (with founder), Service, FAQPage, BreadcrumbList, OfferCatalog, BlogPosting, CollectionPage |
| H1 | Duplicated on the homepage | One keyword-targeted H1 per page, with a clean H1 → H2 → H3 hierarchy (script-checked on all 43 pages) |
| Forms | GHL form + chat widget | Web3Forms to Mike's Gmail, a thank-you page, `generate_lead` to his own GTM, first-touch UTM/gclid on every lead |
| Owner / people | Owner story on /about only | Mike's photo and story on the home page (hero chip + owner section) and the About page |
| Maintenance plans | "Custom pricing," no plan page | `/pool-maintenance-plans/`: 3 plans, comparison table, plan finder, pricing explainer, FAQ |
| City pages | 5 | 10 (added Cayce, Forest Acres, Blythewood, Gilbert, Batesburg-Leesville), each with unique local copy and FAQ; 10 more Lexington County towns listed |
| Blog | 8 posts, internal links to 404s | 8 posts migrated at the same URLs, cross-linked with service and city pages, category pages kept, RSS |
| URLs | — | All existing URLs kept (pages, `/post/`, `/posts/category/`, legal). `/contact-page`, `/posts`, `/terms`, `/home`, `/sitemap`, author and tag pages, the broken `-sc2` URL and the old in-post link targets all 301 |
| Speed | GHL builder JS + chat widget | Static HTML, self-hosted fonts, no render-blocking third parties (GTM loads async) |
| Mobile | Standard | Sticky Call / Text / Free Evaluation bar |

## Commercial Pool Cleaning page (Dec 18, 2026)

- Mike confirmed by email (to Cinnamon) that he does commercial pool cleaning and wants a page for it. New service page at `/services/commercial-pool-cleaning/` (slug matches the GBP service name "Commercial pool cleaning").
- Targets "commercial pool cleaning / service" + Lexington, Columbia, HOA, apartment. Title 51 chars, meta 146, one H1, Service + FAQPage + BreadcrumbList JSON-LD, links to weekly, pump/filter, green-to-clean and salt cell pages, and the 10 city pages via "Where we offer".
- The SC rules section is drawn from SCDES Regulation 61-51 (sections A.45, J.14, J.17, J.18): certified SC pool operator, operator of record inspects 3x/week, daily chlorine/pH log in a bound book kept 18 months, free chlorine 1–8 ppm, pH 7.0–7.8.
- Placed 6th in `SERVICES` so it shows in the homepage service grid (home_count 6); Liner Repair moved off the homepage grid but stays on /services/. Services hub copy, `knows_about` and the contact form's "Pool type" list now include commercial pools.
- Open questions for Mike are in the PR's "Needs client approval" list (property types, visit frequency, operator-of-record role, SC operator certification, opening/closing for community pools).
