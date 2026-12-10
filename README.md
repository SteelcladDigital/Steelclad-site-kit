# Steelclad Site Kit

Steelclad Digital's master template for fast, SEO-first local business websites. One repo holds every client. Each client is a single config file, and the kit generates the pages, structured data, sitemap, AI-crawler-aware robots.txt and form/analytics wiring.

## Quick start

```bash
python3 build.py --list                   # show clients
python3 build.py palmetto-pool --preview  # preview build -> preview/palmetto-pool/ (open index.html)
python3 build.py palmetto-pool            # deploy build  -> dist/palmetto-pool/
python3 build.py all                      # build every client (folders starting with _ are skipped)
```

Needs only Python 3. No npm, no database, no page builder.

## How it's organized

```
build.py                 the generator (shared by every client)
core/site.css, site.js   shared layout + components (colors come from each client's theme)
core/fonts/              12 self-hosted fonts (no Google Fonts calls)
clients/<client>/site.py ALL content + design choices for one business
clients/<client>/assets/ optional: logo.png, photos, og-image.jpg (copied to /assets/)
```

## Making each site different

Everything about a site's look and structure lives in that client's `site.py`.

**Theme**
- `colors`: primary, primary_deep, secondary, secondary_deep, secondary_wash, accent, accent_text, surface (optional: ink, muted, texture = hero texture line color)
- `fonts`: display and body. Choose from: oswald, inter, fraunces, playfair-display, outfit, space-grotesk, dm-sans, archivo, nunito-sans, manrope, bricolage-grotesque, source-serif-4, instrument-serif, work-sans
- `radius`: sharp, soft or round
- `heading_case`: none or uppercase
- `divider`: wave, angle or none
- `texture`: ripples, lines, grid or none
- `hero_layout`:
  - `card`: info card beside the headline
  - `image`: photo, set `home.hero_image`
  - `centered`

**Logo**
- `svg`: inline SVG
- `image`: a file in the client's `assets/` folder
- `text`: wordmark lines

**Optional sections**
- `tiers`: plans, packages, memberships or subscriptions, with an optional comparison table and plan-finder quiz
- `areas`: city and service-area pages, for service-area businesses
  - Footer: always compact (Steelclad standard). It shows a few plain town names plus "All service areas", never a "Service <City>, ST" link for every city page, because that reads as keyword stuffing. Pick the towns with `areas.footer_slugs` (default: the first `footer_count` pages, 5) and add one line with `areas.footer_note`. Set `areas.footer: "compact"` (optional `footer_lead`) to show the towns as one wrapping line instead of a short list.
- `resource`: a guide or calendar page that earns links
- `industries`: a "who we serve" hub plus one page per industry (for businesses that serve several kinds of customers, like an agency). Adds an Industries menu, an `"industries"` home section (add it to `home.order`), a "Who we do this for" line on every service page, and a sidebar link on any blog post tagged `industries: <slug>`. Each page takes `slug, name, icon, short, title, meta, h1, lead, examples, challenges_title, challenges, focus_title, focus, services` (service slugs), optional `plan_html` and `faqs`. Hub: `hub_slug, nav_label, hub_title, hub_meta, hub_h1, hub_lead, home_title`, optional `home_lead, hub_body_html, hub_faqs`. Reference: `clients/steelclad-digital/`. Sites without the block build exactly as before.
- Storefronts: add `address.street` and `hours_table` to get a "Visit us" block with directions instead of area pages

**Home page order:** `home.order` sets which sections appear and in what order.

**Structured data:** `business.schema_type` takes any schema.org type, such as Plumber, HVACBusiness, RoofingContractor, CafeOrCoffeeShop, Dentist, AutoRepair or HomeAndConstructionBusiness.

Two reference clients:
- `clients/palmetto-pool/`: a service-area business (maintenance plans, 8 city pages, seasonal guide)
- `clients/_demo-coffee/`: a fictional storefront with a totally different look (serif type, warm palette, subscriptions, hours and directions, no area pages)

## Starting a new client

1. Copy whichever reference client is closer: `cp -r clients/palmetto-pool clients/new-client`
2. Rewrite `site.py`: business info, theme, copy, services, areas and FAQs. Keep URL slugs that already rank on the old site, and add old-to-new 301s in `redirects`.
3. Put the logo and photos in `clients/new-client/assets/`.
4. Run `python3 build.py new-client --preview` and review.

## Client-approved copy: "sections" layout

For sites whose page copy is final and must be used word for word (e.g. a site designed and approved in GHL), set `"layout": "sections"`. The kit then adds no body copy of its own. Each page in `CONFIG["pages"]` is an ordered list of sections, and the nav and footer come from `CONFIG["nav"]` and `CONFIG["footer"]`. Reference: `clients/veritas-pi/`.

- Page keys: `slug`, `title`, `meta`, `exact_title`, `trail`, `page_type` (AboutPage, ContactPage…), `service` + `service_offers` (Service schema), `schema` (extra JSON-LD), `sections`.
- Section types: `hero` (h1 string or list of lines, `lead`/`paras`, `buttons`, `plain`, `tall`), `text` (`h2`, `paras`, `motto_index`, `list`, `creds`), `audience` (icon cards + `disciplines` tiles), `svc_grid`, `items`, `steps`, `bullets`, `faq` (adds FAQPage schema), `numbered`, `split_cta`, `cta`, `contact` (lead form).
- Text markup: `*gold italic*`, `**bold**`, `[label](/slug/#anchor)`. Everything else is escaped.
- `theme.hero_image`: a photo in `assets/` behind the heroes (overlaid dark). Until the file exists, a CSS background is used.
- Styles: `core/sections.css` (dark editorial look driven by the theme colors), or set `theme.sections_css: "sections-brief.css"` for a light, document-like look. `sx_options` adds markup extras: `utility_bar` (text), `hero_mark`, `subnav` (sticky in-page links on service pages), `contact_split`. (Built for the Veritas option B mockup, Nov 2026; no live client uses it yet.) Fonts added for it: `instrument-serif`, `work-sans` (italic files ship as `<font>-italic.woff2`).

## Blog

Turn it on with the `blog` block in a client's `site.py`. Set `index_slug` (usually `blog`) and `post_prefix`, which is the URL folder for posts. Match the old site's pattern so existing URLs keep ranking: `post` gives `/post/<slug>/` (GHL style), and `blog` gives `/blog/<slug>/`.

Each post is one file at `clients/<client>/posts/YYYY-MM-DD-slug.md`:

```markdown
---
title: Saltwater Pool Maintenance in Lexington, SC: What Your Salt Cell Needs
seo_title: Saltwater Pool Maintenance in Lexington, SC     # optional, shorter <title>
slug: saltwater-pool-maintenance-lexington-sc              # optional, defaults to the filename
date: 2026-11-11
updated: 2026-12-01                                         # optional
description: One or two sentences. Used as the meta description and the card text.
category: Pool Equipment
author: Mike Brazell, owner                                # a person's name gets Person author markup
services: specialized-pool-cleaning, weekly-pool-maintenance  # service slugs, cross-linked both ways
areas: pool-service-lexington-sc, pool-service-irmo-sc        # area slugs, cross-linked both ways
image: blog/salt-cell.jpg                                  # optional, from clients/<client>/assets/
image_alt: Technician cleaning a salt cell
draft: false                                               # true = not built
---

Body in Markdown: ## and ### headings, - lists, 1. lists, **bold**, *italic*,
[links](/services/specialized-pool-cleaning/), > callouts, ![images](/assets/blog/x.jpg).
Internal links start with "/" and work in both preview and live builds.
```

What the build does with each post:
- Creates the post page (BlogPosting markup, breadcrumbs, author, read time, sidebar call to action, related services and areas, "keep reading")
- Adds it to the `/blog/` index (Blog markup, category chips) and the homepage "latest articles" section (add `"blog"` to `home.order`)
- Lists it under "Related articles" on every service page and city page it's tagged with
- Adds it to `/blog/rss.xml` and `sitemap.xml`, with the post date as `lastmod`

Keyword strategy for posts: each post targets one question or informational keyword that a service or city page can't rank for on its own. Tag the posts so they pass authority to the money pages. Never write a post that targets the same keyword as an existing service or city page, because the two pages would compete with each other.

## Forms without GHL: Web3Forms mode

For clients (and Steelclad itself) that don't use GoHighLevel, forms post to [Web3Forms](https://web3forms.com), which emails every submission. No CRM, no tracking script, nothing to host.

```python
"integrations": {
    "form_mode": "web3forms",
    "web3forms_access_key": "...",   # web3forms.com > enter the owner's email > copy the key (public by design)
    "web3forms_subject": "New lead from example.com",   # optional
    "web3forms_cc": "",              # optional second inbox; Web3Forms paid plan only (free plan: use a mail forwarding rule)
    "thank_you_slug": "thank-you",   # optional: builds a noindex /thank-you/ page and sends successful leads there
    "gtm_id": "GTM-XXXX",            # required in this mode (launch blocker): it's the only lead measurement
    "chat_snippet": "",              # optional: any chat embed (e.g. tawk.to), live build only
}
```

What each submission carries: name, phone, email, every form field, which form it came from (`form`), the page it was sent from, and **first-touch attribution** (landing page, referrer, `utm_*`, `gclid`, `fbclid`) remembered from the visitor's first page. The form uses Web3Forms' own `botcheck` spam trap, shows a real error (and keeps the phone number in front of the visitor) if sending fails, works without JavaScript, and pushes a `generate_lead` event to the GTM dataLayer. In GTM: a GA4 event tag on `generate_lead` (mark it as a key event), or count `/thank-you/` page views.

Launch check in this mode: the demo form and a missing `gtm_id` are blockers; the GHL tracking script is not required.

## SEO and AEO standard (Dec 2026)

Google's AI Overviews and AI Mode run on the same index and ranking systems as regular search, so a fast, well-structured, indexable site is still the base for AEO (answer engine optimization). On top of that, the kit and the site skills build every site to be easy for ChatGPT, Claude, Perplexity and Google's AI features to read, trust and cite.

**What the kit does automatically**
- **robots.txt:** everyone may crawl, and the AI search and user-fetch agents (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, DuckAssistBot, MistralAI-User) are named and allowed, so AI answers can cite and link the site. Training crawlers (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, Meta-ExternalAgent, CCBot) are allowed too, unless `"ai_crawlers": {"training": False}`. Blocking training never affects Google Search or AI Overviews. A Cloudflare `Content-Signal` line states the same.
- **Robots meta:** live pages allow full snippets (`max-snippet:-1`). A page must be eligible for a snippet to be used in Google's AI features.
- **Honest modified dates:** `clients/<client>/content-dates.json` stores a hash of each page's content and the date it last changed. `dateModified`, the sitemap's `lastmod` and the guide page's visible "Updated" line use that date. Before Dec 2026 every page claimed it changed on every build, which search engines learn to ignore. Local builds update the file; **commit it with the change** (the hooks remind you). Cloudflare only reads it.
- **Structured data:** one `@graph` per page with the business (`@id` …/#business, sameAs, areaServed, hours, geo, credentials), WebPage (with `inLanguage`), BreadcrumbList, Service, FAQPage, Article / BlogPosting with a named Person author when set.
- **Launch check (`--check`) AEO items** (warnings only, so they never stop a live build): no Google Business Profile link in sameAs, empty social profiles, blog author not a real person, service pages without FAQs, FAQ answers over 90 words, and a reminder to check Cloudflare's AI crawler settings.

**Config for AEO**
- `business.social["google"]`: the Google Business Profile's Maps share link or `?cid=` URL. Goes into sameAs (no footer icon), tying the site to the profile entity.
- `business.no_gbp: True`: the business has no Google Business Profile by choice; silences that reminder.
- `blog.default_author` / a post's `author`: the owner's real name. `resource.author`: same, for the guide page.
- `"ai_crawlers": {"training": False}`: opt out of AI training only (search and answers stay allowed).

**Deliberately not used**
- `llms.txt`: Google says it isn't used for Search or AI Overviews, and 2026 studies found almost no AI tool requests it. Revisit if an answer engine adopts it.
- `aggregateRating` / review schema for the business's own reviews: Google ignores self-serving LocalBusiness review markup, and fabricated or copied ratings are a policy risk.
- FAQ rich results ended in Google in May 2026. FAQPage markup stays because it's harmless and other engines read it, but FAQs earn their place by answering real questions, not for a SERP feature.

**Content rules (in the skills)**: answer-first copy (a direct 1–2 sentence answer under each question-style heading), real customer questions, specific facts AI can quote (prices or ranges, service area, hours, response times, licenses), one canonical NAP that matches the Google Business Profile exactly, named people and real credentials, and unique local detail on every city page.

## More config options

- `contact.slug`: the primary lead page every CTA button points to (default `contact`). Example: `"strategy-call"`.
- `lead_pages`: extra pages built like the contact page (same form, own copy), so an old `/contact` or `/quote` URL can stay a real page. Each entry overrides any `contact` key: `slug`, `title`, `meta`, `h1`, `lead`, `form_name`, `next_steps`, `faqs`, `steps`, `body_html`, `page_type` (e.g. `ContactPage`).
- Form fields (on `contact`, a lead page, or `home.form.form`): `extra_inputs` (name, label, autocomplete, required, full width), `selects` (use `""` as the first option for a "Choose one" placeholder, set by `select_placeholder`), `select_names`, `required_selects`, `consent_text` (SMS consent checkbox), `email_required`, `city_select`, `plan_select`, `success`.
- `home.form` + `"form"` in `home.order`: the lead form right on the home page.
- `tiers.items[].price` + `price_amount` (e.g. `"497"`): shows the price and adds it to the structured data as a monthly offer. `tiers.addons`: a priced add-ons list on the plans page.
- `blog.category_prefix` (e.g. `blog/c`, GHL style) + `blog.categories`: category archive pages, so old category URLs keep working. Map each category name to a slug, or to `{slug, h1, title, lead, meta}`.
- `business.legal_entity`, `founder`, `slogan`: extra organization structured data.
- `business.credentials` ([(name, issuer, url)]) and `business.member_of` ([(org, url)]): certifications and memberships in the structured data (`hasCredential`, `memberOf`). `home.credentials` + `"credentials"` in `home.order`: linked credential cards on the home page.
- `reviews_display: "carousel"` (+ optional `reviews_interval` ms, default 6000): reviews as a rotating carousel, 3 across on desktop, 2 on tablet, 1 on phones, with arrows, dots, swipe and keyboard; pauses on hover/focus/touch and stays still with reduced motion. Default is the static grid.
- `areas.pages[]` overrides for regional or out-of-state pages: `region` (e.g. `"NC"`), `title`, `meta`, `h1`, `crumb`, `place_type` / `place_name` (schema areaServed). `zips` is optional. `theme.colors.texture`: hero texture line color.
- Pages built with `noindex` (thank-you, 404) are left out of `sitemap.xml`.

## More layout options (added for Bright Janitorial, Nov 2026)

- `theme.header_bg` + `theme.header_ink`: a colored header (e.g. the client's brand teal) with any nav text color, for when white text fails contrast. `theme.topbar_bg` sets the thin top bar's color (default `primary_deep`). `theme.logo_plate` puts a plate behind the logo (`True`: header + footer, `"footer"`: footer only), colored by `theme.logo_plate_bg` (default white). `logo.display_height` sets the header logo height in px. `integrations.google_reviews_label` renames the Google reviews button (leading ★s render in the accent color).
- `custom_pages`: free-form pages built from sections (`cards` with icons and links, `list`, `html`), with FAQs, Service markup and an optional top-nav link (`nav_label`). Example: Bright's `/facilities-we-serve/`.
- Service pages: optional `offer_name` (lowercase phrase for "Where we offer …" / "Questions about …" when the name doesn't read well, e.g. "medical & healthcare cleaning"), `intro_html`, `sections` [(h2, html)], `why_title` + `why`, `faq_title`, `related_title` + `related` [(slug, one-liner)], `cta_title` / `cta_text`, `photos_pairs`. `signs` items can be (bold lead-in, text) tuples.
- `services_hub`: optional `body_html`, `faqs`, `schema_service`.
- Galleries: `home.gallery.pairs` / `about.photos_pairs` lay before/after photos side by side.
- `areas.footer: "short"` lists plain city names in the footer instead of repeated "Service + City, ST" anchors; `areas.footer_limit` shows the first N plus an "All N service areas" link; `areas.footer_title` renames the column.
- `areas.pages[].zips` is optional. Lead pages show `business.address.street` when set.
- Web3Forms `generate_lead` now waits for GTM (`eventCallback`, 2 s timeout) before redirecting to the thank-you page.

## GoHighLevel integration

GHL stays the lead inbox, automation engine, chat, reviews and Social Planner. The website just feeds it. Everything lives in `integrations` in the client's `site.py`.

| Setting | Where to get it in GHL | What it does |
|---|---|---|
| `ghl_tracking_snippet` | Settings → External Tracking → Copy Script (paste the whole `<script …></script>`) | Added to every page of the live build (never the preview). Gives source/UTM attribution and page views in GHL, and captures the native form. **Required to launch.** |
| `form_mode: "ghl_embed"` + `ghl_form_id` | Sites → Forms → your form → Integrate | Contact page shows the GHL form (iframe). The most proven option, and the default. |
| `form_mode: "native"` | (uses the tracking snippet) | Contact page shows the site's own styled form. The tracking script captures submissions into GHL Contacts and Form Submissions. If the script didn't load (ad blocker or outage), the visitor sees "please call or text" instead of a false "sent". Includes a hidden spam trap. |
| `ghl_chat_widget_id` | Sites → Chat Widget | Chat bubble on every page |
| `gtm_id` | Google Tag Manager | GA4 and conversion tags |
| `google_reviews_url` | Google Business Profile | "Read more reviews on Google" button |
| `google_review_write_url` | GBP → "Ask for reviews" link (`g.page/r/…/review`) | "★★★★★ Leave us a Google review" button under the reviews + "Leave a Google Review" footer link |

Without a form ID or native mode, the contact page shows a **demo form** that clearly says it's a preview. The launch check blocks it.

**In GHL, for every client:**
- A workflow on the form submission (embed) or on "External form submitted" (native) → notify the owner by SMS and email, plus your normal follow-up.
- Social Planner → New Post → RSS Post → `https://<domain>/blog/rss.xml`, so new blog posts auto-share to Facebook, Instagram and GBP.

## Launch check (nothing falls through the cracks)

```bash
python3 build.py palmetto-pool --check
```

**Blockers** (any one stops a launch):
- Demo form still in place
- Missing GHL tracking script
- Placeholder legal pages: write them to `clients/<client>/legal/<slug>.md`
- Blog posts not yet migrated from the old site, since their URLs would 404
- Placeholder reviews
- `example.com` domain

**Warnings** (things to verify by hand):
- Send a real test lead and confirm it lands in GHL and the owner gets notified
- GTM, the Google reviews link, the share image, and a text placeholder logo

Until `"launched": True`, every page carries `noindex, nofollow`, so a `pages.dev` preview shared with the client can never compete with their current site in Google. Setting `launched` switches indexing on.

Set `"launched": True` in the client's `site.py` when the domain points to Cloudflare. From then on, any blocker **stops the Cloudflare build**, so the live site keeps serving its last good version instead of shipping a broken form or a 404.

## Deploying (Cloudflare Pages, free)

Each client is its own Cloudflare Pages project, and every project builds from this one repo. The free plan covers unlimited bandwidth, up to 100 projects and free SSL.

**First time only:** create a free account at dash.cloudflare.com, then go to **Workers & Pages → Create → Pages → Connect to Git** and authorize GitHub for the `SteelcladDigital` account.

**For each client:**
1. Go to **Workers & Pages → Create → Pages → Connect to Git** and pick `Steelclad-site-kit`.
2. Name the project after the client, for example `palmetto-pool`. That gives a free preview address like `palmetto-pool.pages.dev`.
3. Build settings:
   - Framework preset: **None**
   - Build command: `python3 build.py palmetto-pool`
   - Build output directory: `dist/palmetto-pool`
   - Production branch: `main`
4. Click **Save and Deploy**, then review the `*.pages.dev` link with the client.
5. When the client approves, go to **Custom domains → Set up a custom domain** and follow the DNS steps. SSL is automatic.
6. Submit `https://domain/sitemap.xml` in Google Search Console and in Bing Webmaster Tools (import from Search Console; Bing feeds ChatGPT search and Copilot).
7. In the domain's Cloudflare dashboard: turn on **Caching → Configuration → Crawler Hints** (pings Bing and Yandex through IndexNow when pages change) and check **AI Crawl Control** so AI search crawlers aren't blocked at the edge.

How it behaves:
- Every push to `main` rebuilds all client sites, which is harmless because each one only changes if its files did.
- Pushes to any other branch create a private preview URL, which is handy for showing a client changes before they go live.
- `_redirects` (old URLs → new) and `404.html` work on Cloudflare Pages as-is. Each `redirects` entry is `(from, to)` for a 301, or `(from, to, 302)` for a temporary redirect such as a billing-portal short link.

**Social share image:** the build creates `og-image.jpg` automatically when Pillow is installed. Cloudflare's build environment doesn't have Pillow, so run one local build per client and commit the result to `clients/<client>/assets/og-image.jpg`. Better still, add a real 1200×630 photo there.

## Pre-launch checklist (per client)

1. `python3 build.py <client> --check` shows **READY TO LAUNCH**.
2. Client approved the preview, including every fact: services, plans and prices, hours, areas, certifications.
3. Cloudflare Pages project created and reviewed on `<project>.pages.dev`.
4. Custom domain added. Set `"launched": True` and push.
5. Live test: submit the form and confirm the lead email (Web3Forms) or GHL contact arrives, and that `generate_lead` shows in GA4 Realtime.
6. Search Console and Bing Webmaster Tools: verify the site and submit `sitemap.xml`. Request indexing for the home page and money pages.
7. Cloudflare: Crawler Hints on; AI Crawl Control allows AI search crawlers; "Block AI bots" off unless the client asked for it.
8. Update the Google Business Profile website link (and every directory listing) so the site, the profile and the listings show the same name, address and phone.

## Claude Code hooks (`.claude/`)

When Claude Code works in this repo, `.claude/settings.json` runs these checks automatically:

| Hook | When | What it does |
| :- | :- | :- |
| `guard_scope.py` | Before any file edit | The first client a session edits becomes its client. Edits to another client's folder, or to `build.py` / `core/`, are blocked until you approve. |
| `post_edit.py` | After any client or kit edit | Runs the deploy build (and the standards scan) right away. A kit edit rebuilds every client. |
| `pre_push.py` | Before `git push` | Builds and scans every client the push changes (all of them if kit code changed). Blocks the push if a site won't build or a live site has a hard issue. |
| `stop_gate.py` | When Claude tries to finish | Won't accept "done" while a touched site fails. Gives up after 3 tries and tells you what's left. |

**Hard issues** (block live sites): build failure, GHL code left in a Web3Forms site, GTM missing from pages (or no `no_analytics` opt-out), placeholder text visitors can see.
**Standards** (reported, not blocking): footer not compact, missing title / meta description / single H1, no committed `og-image.jpg`, robots.txt without the sitemap or AI crawler rules, uncommitted `content-dates.json`.

Approve a blocked edit (lasts 4 hours):

```bash
python3 .claude/hooks/scope.py allow teal-outdoor   # another client's folder
python3 .claude/hooks/scope.py allow core           # build.py / core/
python3 .claude/hooks/scope.py status
```

Hooks catch Claude's Edit/Write tools; a file changed with a shell command skips the scope guard, but is still caught by the push check and the finish check.
