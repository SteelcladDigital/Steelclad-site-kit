# Shealy Elite Gutters: prospect concept (not a client)

Built Dec 4, 2026 as a pitch mockup. Branch `prospect/shealy-elite-gutters` only; never merge to `main`, no Cloudflare Pages project, `launched` stays off.
Mockup settings: `concept_banner` on every page, demo form (never sends), no GTM/analytics, noindex.

## Facts gathered (Dec 4, 2026)
- **Name:** Shealy Elite Gutters (GBP, Facebook); Shealy Elite Gutters LLC (Angi, HomeAdvisor)
- **Phone:** (803) 606-2997 (Google says it accepts texts)
- **Address:** GBP shows none (service-area business). Angi lists 114 Cheshire Road, Lexington, SC 29072, but its URL slug files them under "barr".
- **Hours (GBP):** Mon–Fri 7 AM–7 PM, Sat 11 AM–5 PM, Sun 12:30–4:30 PM. Other directories show slightly different hours.
- **GBP category:** Gutter service. No website on the profile ("Add website" prompt showing).
- **Reviews:** Google 5.0 (15). Angi 5.0 (4, all July 2026, "Approved" badge). HomeAdvisor listed (not opened). Reviewers name **Jerryd** (one says "Jerry").
- **Facebook:** 100 followers, 25 following (Dec 18). Posts read while signed in on Dec 18: regular job posts (new construction, custom homes, neighboring homes done together), plus tips on cleaning and shingle grit. They mention 6" K-style and half-round gutters, black and white seamless gutters, gutter guards, free estimates and "Serving Lexington, Columbia, and surrounding areas." One post is tagged in Sandy Run. The intro links Instagram and TikTok (@shealyelitegutters).
- **Services (GBP description):** seamless installation and replacement, gutter guards, downspouts, fascia metal, drainage, for residential and new construction. Reviews add cleaning and clog removal. Angi adds galvanized install and repair.
- **Logo:** navy and green mountain/roof mark with a "SHEALY ELITE GUTTERS" serif wordmark. Taken from the Facebook profile picture (1024px) on Dec 18 and laid out side by side for the header (`logo.png`, white `logo-footer.png`, `logo-light-bg.png` for schema). Swap in the original file when we get it.

## Citation clean-up (pitch point)
1. Hours differ between Google and other directories. Make them all match the GBP.
2. Angi files the business under "barr" while showing a Lexington address. Confirm the address and whether to show it.
3. Name: "LLC" on Angi and HomeAdvisor vs. plain on Google and Facebook. Pick one canonical format.
4. GBP has no website. Add one once the site is live.
5. Not yet found: Yelp listing (Google image results point to one), BBB, Nextdoor, Apple Maps, Bing. Check these during the audit.

## Confirm with the owner before anything goes live
- Owner's name and role. Is Jerryd the owner? Needed for a "Meet the owner" section and the about page.
- Service towns beyond Lexington and Columbia (West Columbia, Cayce, Irmo, Chapin, Gilbert, Red Bank?). Only Lexington and Columbia have pages now.
- Gutter materials, sizes and colors (aluminum? galvanized? 5" or 6"?), guard brand, any warranty.
- Licensed and insured? Years in business? Nothing about these is on the site.
- Whether to show the street address.
- Payment methods (Angi lists credit cards).
- Permission to quote reviews by first name and last initial (all quoted word for word from Google and Angi).
- Logo file and photos at full size (see the shot list).
- Permission to use the Facebook job photos on the site (19 in `assets/photos/`, captured Dec 18 at up to 1200px). Captions only describe what's visible.
- Domain: `shealyelitegutters.com` is a placeholder; availability not checked.

## Competitors (Google, "seamless gutters lexington sc", Dec 4)
- **Map pack:** The Seamless Brothers (5.0, 83 reviews; has a website with service-area pages; also runs Local Services Ads), Crosby Roofing and Gutters (4.9, 1.3K), **Shealy Elite Gutters (5.0, 15, no website)**.
- **Ads:** Southern Industries (75%-off offer), Midlands Roofing & Exteriors (LSA, 437 reviews).
- **Organic:** Seamless Brothers, N2N Seamless Gutters, Joe's Guttering, Cantey Gutters, The Guttermen, Beaver Roofing (has a cost guide).
- **Gap Shealy can own:** honest, owner-level service (only needed work quoted, debris shown in a bucket) plus evening and weekend hours. Competitors list Mon–Sat 8–5 or 24-hour call centers. No local gutter site leads with the "you see what came out" transparency.

## Design brief (light benchmark)
- The phone number and a free-estimate button sit in the first screen, plus a sticky call/text bar on phones.
- Trust in the first scroll: the real 5.0 rating, locally owned, free estimates, open evenings and weekends.
- The hero card lists what reviewers actually say, instead of stock promises.
- One page per service, written around the symptoms homeowners see ("water pours over the edge", "beds wash out").
- Local-conditions cards (pine straw, downpours, fascia rot, leaky seams) link to the service pages.
- Navy and green from their logo, Archivo headings, a clean contractor look. No stock photos. Dec 18: white header with their logo, photo hero (white farmhouse), home "Our work" gallery, an Our Work page (18 photos), and photos on every service page and the About page.
- Benchmark was a quick pass, not the full 5–8 national site review.

## Photo shot list (to request)
Before/after of a seamless install, the debris bucket after a cleaning, Jerryd on a job (with the truck or trailer if branded), the gutter machine forming a run, guards installed, a fascia wrap close-up, a new-construction job, a drainage fix or downspout extension. The cover photos on Facebook (finished homes) could work at full size.

## If they sign
Remove `concept_banner`, add Web3Forms + GTM, add the logo and photos, confirm the list above, add more city pages, write the privacy policy for real (the current one is a draft), commit the share image, then follow the normal launch steps.
