# Veritas Investigative Group: rebuild notes

Owner: Mark Henson · Lexington, SC (service area, address hidden) · (803) 904-1755 · mark@veritaspigroup.com
Domain: veritaspigroup.com (GoDaddy, not live, not connected) · SLED License No. 4362

- Build: `python3 build.py veritas-pi` → `dist/veritas-pi` · Preview: `python3 build.py veritas-pi --preview`
- Branch: `veritas-pi-group` (not merged). `launched` is off. `--check`: no blockers.
- Source: 14 GHL preview pages (never live). **All body copy is verbatim from GHL and client-approved.** Only titles, meta descriptions, alt text, schema and links were added.

## Page map (same pages and order as GHL)

| # | GHL page | New URL |
|---|---|---|
| 1 | Home | `/` |
| 2 | Services | `/services/` |
| 3 | About | `/about/` |
| 4 | Founder | `/about/founder/` |
| 5 | Contact | `/contact/` |
| 6 | Private Investigations & Surveillance | `/services/private-investigations-surveillance/` |
| 7 | Attorney & Litigation Support | `/services/attorney-litigation-support/` |
| 8 | Insurance Investigations | `/services/insurance-investigations/` |
| 9 | Corporate & Business Investigations | `/services/corporate-business-investigations/` |
| 10 | Polygraph Services | `/services/polygraph-services/` |
| 11 | Critical Investigative Response | `/services/critical-investigative-response/` |
| 12 | International Investigative Services | `/services/international-investigative-services/` |
| 13 | Background & Due Diligence | `/services/background-due-diligence/` |
| 14 | Security Consulting & Risk Management | `/services/security-consulting-risk-management/` |

No redirects, because nothing was live or indexed.

## Before launch: status (updated Nov 24)

1. **Lead inbox:** confirmed working (mark@veritaspigroup.com). Still send one test lead from the live domain at launch.
2. **Hero photo (Option A):** on hold. The team likes it without the photo, so the CSS navy/gold background stays. Drop a photo in `assets/hero.jpg` only if that changes.
3. **Logo:** a transparent cut of `02_horizontal_logo` is in use (see below). Better source files are still to be discussed with Mark.
4. **FCRA wording** on the Background FAQ: still open. Undecided whether counsel should review.
5. **Polygraph "examiners" (plural):** confirmed correct per Mark's master content document.
6. **SLED License #4362:** confirmed current and correct.
7. **Copyright year:** now automatic. The footer uses `{year}`: the build fills the current year and `site.js` updates it on every visit.
8. **About > Founder** label: approved.
9. **Email added for Mark's review:** mark@veritaspigroup.com in the footer contact block and as a button beside "Call Veritas" on the Contact page (`footer.show_email`, contact section `show_email`).
10. **Privacy Policy: DRAFT for Mark's approval** at `/privacy-policy/` (`legal/privacy-policy.md`), linked in the footer. It covers the contact form (Web3Forms), Cloudflare hosting logs, Google Tag Manager/Analytics, campaign attribution stored in the browser, no selling of data, legal-process disclosure, retention, security, children and contact details. Not legal advice; Mark (or his attorney) should approve it before launch. Update "Last updated" when approved.

**Copy changes applied Nov 24 (client rules, both options):**
- Name pattern: "Veritas Investigative Group" or "Veritas" only. The Services page lead "Veritas Group provides…" is now "Veritas Investigative Group provides…".
- Short dash: every em dash (—) in site content is now a short dash (-).

## Placeholder / template content flagged

- The phone placeholder `+1 (555) 000-0000` in the contact form is the GHL default. It's only a placeholder, not shown as a number, and was kept.
- No fake testimonials, stock team names or lorem ipsum were found. The phone number and SLED number are consistent on every page.
- No GHL code, form, chat widget or tracking was carried over.

## What changed vs. GHL (markup and UX only, no copy)

- **One H1 per page.** GHL's home hero was three separate H1s; it's now one H1 on three lines. FAQ questions moved from H4 to accordion buttons, so there are no skipped heading levels.
- **Links added on existing words:**
  - Services-page "Learn More" and the home discipline tiles were plain text in GHL; they now link to their pages.
  - "Our Philosophy", "Critical Investigative Response" and "Background & Due Diligence" link where the copy mentions them.
- **Contact form** posts to Web3Forms with the same fields: First/Last optional; Phone, Email and Nature of Request required. Each submission carries first-touch UTM/gclid attribution and pushes `generate_lead` to GTM. The success and error messages are kit wording ("Thanks! We got your request…" / "please call…").
- **Header and footer** match GHL. The nav dropdown is navy with gold hover instead of GHL's white box. The mobile hamburger menu is new, and so is a fixed **Call / Contact bar** on phones.
- **Removed GHL scroll animations,** which hid text until scrolled into view, and the GHL load weight. Fonts are self-hosted: Instrument Serif (synthetic bold, as GHL renders it) and Work Sans.
- **Not added:** thank-you page, visible breadcrumbs (schema only), reviews. The Privacy Policy draft was added Nov 24 (see above).

## SEO added

- Unique titles (≤ 60 chars) and metas (≤ 155) per page, targeting "<service> + South Carolina / Lexington SC".
- Schema:
  - ProfessionalService business with areaServed (Lexington, Columbia, South Carolina), the SLED license as `hasCredential` + `identifier`, founder, slogan and knowsAbout.
  - Every page: WebPage + BreadcrumbList.
  - Service pages: Service with an OfferCatalog of sub-services, plus FAQPage from the existing Q&As.
  - Founder page: Person (Mark Henson, memberOf the 5 associations).
  - About, Contact and Services hub: AboutPage, ContactPage and CollectionPage + ItemList.
- Sitemap, robots and canonical tags on veritaspigroup.com. Share image: `assets/og-image.jpg` (logo on navy).

## Suggested copy changes (NOT applied: for Mark's approval)

1. ~~No local wording in the body copy~~ Done Nov 30: Lexington/Columbia wording approved and added. "Lexington" and "Columbia" never appear on the site; only "South Carolina". This is the biggest ranking gap for "private investigator Lexington SC / Columbia SC". Even one line on the home page and the PI page ("based in Lexington, serving Columbia and the Midlands") would help.
2. **The home "Confidential Consultation" card repeats the H2 and lead word for word** right beside them. Suggest card text like "Free, confidential first conversation. Call (803) 904-1755."
3. **Reviews:** none yet. Once GBP is set up, add 2–3 real reviews (attorneys/adjusters especially).
4. **Small wording fixes:**
   - "conducted objectively" repeats "objective" in Internal & Workplace Investigations.
   - Nav label "Critical Invest Response" is abbreviated.
5. **Photo of Mark** on the Founder page. PI clients hire the person; a professional headshot builds trust.
6. **Response-time promise** (e.g. "calls returned same business day") if Mark can commit to it.

## Tracking

- GTM `GTM-KF4BGX7C` (client's own account) is on every page.
- Web3Forms submits push `generate_lead`. In GTM, add the GA4 tag + a `generate_lead` event (key event) + a `tel:` click trigger (`phone_click`), per the project's GTM/GA4 guide.

## Kit additions (generic, every client can use them)

- `layout: "sections"`: pages built from ordered content sections in `CONFIG["pages"]` (hero, text with creds/list, audience cards, service grid, items, steps, bullets, faq, numbered, split_cta, cta, contact form). The nav and footer come from config. Intended for client-approved copy that must be used word for word.
- Fonts `instrument-serif` and `work-sans`, with italic files (`<font>-italic.woff2`). Single-weight fonts get synthetic bold.
- Lead form options:
  - `name_split` (first/last), `name_required`, `first_label`/`last_label`, `email_label`
  - `placeholders`, `message_required`, `submit_class`; `note` is now optional
- `business.area_served`, `business.schema_extra`, and `exact_title` on pages.
- All reference clients still build unchanged.

## Cloudflare previews (Nov 24)
- Both options get their own Pages project, built from branch `veritas-pi-group`. Option A: `veritas-pi` → `dist/veritas-pi`. Option B: `veritas-pi-b` → `dist/veritas-pi-b`.
- Until `launched: True`, the kit marks every page `noindex, nofollow` (kit-wide rule from main), so the pages.dev preview stays out of Google. (A Veritas-only `preview_noindex` switch was dropped in favor of it when main was merged on Nov 30.)
- At launch: merge `veritas-pi-group` into main, switch the chosen project's production branch to `main`, delete the other project and client folder, then add the custom domain.

## Nov 30: Mark chose Option A
- Privacy Policy: minimum age changed from 13 to 18 (section renamed "Privacy of minors"). Still a draft pending Mark's final approval.
- Founder page: Mark's headshot (`assets/mark-henson.jpg`, cropped 4:5 from `source/Mark_Henson_Profile_Picture.jpeg`) beside the hero heading, with a gold offset frame; stacks above the heading on phones. Added as `image` on the Person schema. Kit: hero `portrait` option.
- Lexington/Columbia wording approved by Mark and moved into Option A as plain text, matching what he saw highlighted in Option B:
  - 12 phrases, applied everywhere each sentence appears (service pages, the Services hub summaries, the home split card and the contact lead).
  - 10 city page titles.
- Option B removed (`clients/veritas-pi-b` deleted). Its stylesheet `core/sections-brief.css` and the `sx_options` stay in the kit. **Delete the `veritas-pi-b` Cloudflare Pages project.**
- Nov 30: **Privacy Policy approved by Mark** ("Last updated: November 30, 2026"). **Logo:** launch with the current transparent cuts; better source files later. Email on the site: Mark to confirm. FCRA wording: still open.
- Nov 30: **FCRA resolved.** Mark kept the "What This Covers" line as is and replaced the FAQ answer with: "Veritas conducts background screening in accordance with applicable federal and state law, including the FCRA where it applies." The FAQPage schema uses the same text.

## Dec 2, 2026: LIVE on veritaspigroup.com
- DNS moved from GoDaddy to Cloudflare (Microsoft 365 email records kept, all DNS only; GoDaddy Website Builder A records and old www CNAME removed).
- Pages project `veritas-pi`: production branch `main`; custom domains veritaspigroup.com + www.
- `"launched": True`: pages are now `index, follow`; any launch blocker stops the build.
- www → root: Cloudflare Redirect Rule (template "Redirect from WWW to root", 301, query string kept), tested Dec 2.
- Next: GTM GA4 tags and publish, one test lead, GSC + Bing + sitemap, delete GHL sub-account, 30-day indexing check (about Jan 1, 2027).
- Tracking: GTM `GTM-KF4BGX7C` (in the site), GA4 Measurement ID **`G-TZJWED6EMT`** (in a GTM tag only, never in the site). Events: `generate_lead` (after a confirmed Web3Forms send), `phone_click` (tel: links). Mark both as key events in GA4 24–48h after publishing.
- GTM Version 2 published Dec 2, 2026 10:59 AM ("Add Google tag, GA4 event tags, triggers"): GA4 – Google Analytics (Initialization – All Pages), GA4 Event – generate_lead, GA4 Event – phone_click. Next: mark both as key events in GA4 after 24–48h; set data retention to 14 months.
- Dec 2: Professional Affiliations (Founder page + Person schema) cut to Mark's two: SCALI and DEAFNA (Drug Enforcement Association of Federal Narcotics Agents). NALI, ACFE, NCISS and WAPI removed until he joins.
- Dec 2: Mark does NOT want links from the site to SCALI or DEAFNA. Keep the affiliation names as plain text, with no links in the page or schema. He also declined association directory listings for now; revisit later.
- Dec 22: experience wording is "over 20 years" everywhere (never "20 years federal"). Services page lists all four Background & Due Diligence services. Home "Confidential Consultation" card rewritten (no longer repeats the text beside it). **Mark does NOT want a specific response or callback time mentioned on the site.** "Free" consultation is unconfirmed, so it isn't used.

## Dec 22, 2026: Columbia service area page (branch `veritas-columbia-page`, awaiting Mark's approval)
- New page `/private-investigator-columbia-sc/`, target "private investigator Columbia SC". New copy, not from GHL. **Merge to `main` only after Mark approves.**
- The word "Columbia" in existing copy now links to it (home, Services hub, 7 service pages). No approved wording was changed.
- One city page on purpose: no near-duplicate town pages. Decide on others from Search Console data in January.
- Sources: court addresses from richlandcountysc.gov and scd.uscourts.gov; contract rule from S.C. Code Ann. § 40-18-70(F).
- Redesigned the same day at Steelclad's request (the first version looked like the Services page). Layout: `pages/columbia-top.html`, `pages/columbia-end.html` and `assets/columbia.css`; the FAQs and SEO fields stay in `site.py`. The map is drawn from real coordinates and simplified.
- Dec 24: Services hub title changed from "Private Investigators in Lexington & Columbia, SC" to "Private Investigation Services in South Carolina | Veritas" so it doesn't compete with the Columbia page (Steelclad's SEO call). Goes live with the Columbia page.
