# Link-building plan — Trafalgar Supermarket & Cellars

**Written:** 2026-12-01. **Baseline:** 0 referring domains, DR 0 (see `00-baseline-audit.md`).
**Target:** 15–25 referring domains in 90 days, all defensible — local, relevant, and earned for a real
reason. No purchased links, no PBNs, no guest-post farms, no reciprocal-link rings.

All Domain Ratings below were read from the Ahrefs public DR API on 2026-12-01. DR is a whole-domain
figure: a link from a deep page on a DR 92 site is worth far less than the number suggests. It is here to
rank effort, not to promise equity.

---

## Phase 0 — Prerequisites (do these first, this week)

Nothing in Phase 1+ works until these are done.

| # | Task | Why it blocks |
|---|---|---|
| 0.1 | **Fix the 502 on `trafalgarsupermarket.com.au`** (Foodlink host) | Links to a dead site pass nothing; directory submissions auto-reject |
| 0.2 | **Choose the canonical domain** — `trafalgarsupermarket.com.au` *or* `trafalgar.net.au` — and 301 the other to it | Otherwise every link you earn is split across two domains |
| 0.3 | **Lock one NAP set** (legal name, address, one phone, one email) and record it in `nap.md` | Every citation built on the wrong number is rework |
| 0.4 | **Reconnect Google Search Console** + add Bing Webmaster Tools | Only free source of truth for which links Google counts |
| 0.5 | **Delete the `Trafalgar, VIC 3824` / `info@trafalgar-supermarket.com` placeholders** from `content-manager.tsx` | A wrong-state address leaking to the public confuses local relevance |
| 0.6 | Add `LocalBusiness` + `GroceryStore` schema with the canonical NAP, hours and `sameAs` links to the GBP/social profiles | Makes every citation you then build machine-readable as the same entity |

Recommendation on 0.2: keep **`trafalgarsupermarket.com.au`** as canonical. It is the host search engines
have already indexed pages on, it matches the trading name, and it is the exact-match of the brand people
search. Redirect `trafalgar.net.au` to it.

---

## Phase 1 — Platform profiles and core citations (week 1–2)

Not "link building" in the classic sense — these are mostly nofollowed — but they are the foundation of
local visibility and they are free. Do all of them before chasing a single editorial link.

### 1a. The three that matter most
| Target | DR | Notes |
|---|---|---|
| **Google Business Profile** | — | Claim/verify. Full category set (`Supermarket`, `Liquor store`, `Grocery store`), hours, 20+ photos, products, Q&A. The single biggest local lever. |
| **Apple Business Connect** | 97 (`apple.com`) | Free. Feeds Apple Maps and Siri. Badly underused by independents. |
| **Bing Places for Business** | 93 (`bing.com`) | Free. Also feeds Copilot answers. |

### 1b. Core Australian citations — all free tiers
| Target | DR | Link type |
|---|---|---|
| `localsearch.com.au` | 85 | Citation |
| `yellowpages.com.au` | 83 | Citation |
| `truelocal.com.au` | 78 | Citation |
| `yelp.com.au` (claim the existing Marsfield listing) | 75 | Citation — **already exists, unclaimed** |
| `hotfrog.com.au` | 72 | Citation, often followed |
| `mycommunitydirectory.com.au` | 65 | Citation — also syndicates into council directories |
| `startlocal.com.au` | 59 | Citation |
| `aussieweb.com.au` | 56 | Citation |
| Facebook Page + Instagram business profile | 100 / — | Nofollow, but primary entity signals |

**Skip:** `cylex.com.au` (DR 29), `aus-places.com` (DR 0.3), `whereretail.com` (DR 0), and the rest of the
scraper layer. You cannot usefully control them and they add nothing. Do file a correction with
`magicpin.com` for the *North Epping* error — a wrong suburb in circulation is worse than no listing.

### 1c. Fix the wrong data already out there
Submit a correction to every listing in the §3 table of the audit that carries the wrong phone, the wrong
suburb or `trafalgar.net.au`, once 0.2 and 0.3 are settled.

---

## Phase 2 — Local and community links (week 2–8)

This is where real earned links come from for a business like this one. Each needs a genuine reason to
exist, which means each needs the store to actually do something.

| Priority | Target | DR | What it takes |
|---|---|---|---|
| **High** | **Kent Road Public School P&C** (`kentroad-p.schools.nsw.gov.au`) | 92 | Sponsor the fete / donate raffle prizes or BBQ supplies. ~500 m from the store. A real `.nsw.gov.au` link. See `02-gov-edu-backlinks.md`. |
| **High** | **Macquarie University** — Kickstart sponsors / club sponsorship (`students.mq.edu.au`) | 84 | O-Week sponsorship or a student club deal. Their sponsor page already lists local food businesses. See `02-gov-edu-backlinks.md`. |
| **High** | **City of Ryde** — Community Directory / events (`ryde.nsw.gov.au`) | 92 | Needs a community-service angle, not a shopfront listing. See `02-gov-edu-backlinks.md`. |
| Medium | **Macquarie Park Ryde Business Chamber** (`macquarieparkrydechamber.com.au`) | 25 | Paid membership → member-directory listing. Low DR but highly local and relevant; also the route into council and MQ networks. |
| Medium | **Ryde District Mums** (`rydedistrictmums.com.au`) | 28 | Local parenting site that runs business and event listings. Natural fit for a family-run grocer. Pitch a local offer or event. |
| Medium | **West Ryde Chamber of Commerce** (`westrydechamber.com.au`) | 15 | Second chamber. Only if membership is cheap. |
| Medium | **Return and Earn** container-deposit site locator (`returnandearn.org.au`) | 63 | If the store hosts (or applies to host) a return point. *Unverified whether locator pages carry a followed website link — check before counting on it.* |
| Medium | **Foodlink / supplier and banner pages** (`myfoodlink.com`, DR 58; plus your wholesaler's store locator — `iga.com.au` is DR 73 if you trade under that banner) | 58–73 | Ask your platform rep and wholesaler to list the store with a website link. Often a five-minute email; frequently forgotten. |
| Medium | **Local sports clubs** — Marsfield/Ryde junior football, cricket, netball | varies | Jersey or scoreboard sponsorship → sponsor-page link. Cheapest reliable local links in Australia. |
| Lower | **OzHarvest / Foodbank NSW** (`ozharvest.org` 75, `foodbank.org.au` 76) | 75–76 | Become a food-donation partner. Partner listings are not guaranteed; do it for the surplus-stock benefit and treat any link as a bonus. |
| Lower | **Weekend Notes** (`weekendnotes.com`) | 73 | Contributor-written local guides. Pitch a "best bottle shops in Ryde" style piece — editorial, not paid. |

**Do not** pitch Broadsheet (DR 80), Time Out (90) or Concrete Playground (74). They cover Sydney
hospitality and specialty retail, not suburban supermarkets. A rejected pitch costs nothing, but ten of
them cost a week.

---

## Phase 3 — Content worth linking to (month 2–3)

With 0 referring domains the realistic unlock is not "great content", it is *locally useful* content that
gives the Phase 2 contacts something to link at.

1. **Macquarie Park / Marsfield student guide** — "Where to shop for groceries near Macquarie University".
   Opening hours, what's cheap, delivery radius, international-food range. This is the asset that makes a
   MQ club or accommodation page willing to link, and it is the page students actually need.
2. **Local delivery / click-and-collect page** with a named suburb list (Marsfield, Macquarie Park, North
   Ryde, East Ryde, Epping). Earns links from community groups and gives the council community angle
   something concrete.
3. **"Since 1984" store history page.** Forty-plus years of local trading is a genuine local-press and
   local-history hook — and the kind of thing council heritage or community pages do link to.
4. **Seasonal bottle-shop guides** (Christmas, Australia Day, Easter) — the one category where a bottle
   shop can earn links and rank organically. Keep alcohol content compliant: no price-led promotion of
   rapid consumption, correct responsible-service messaging, age-gating where required.

---

## What to measure, and when

| Metric | Tool | Cadence |
|---|---|---|
| Referring domains | OpenRush `inspect_backlinks` (`view: ["authority"]`) | Monthly |
| Domain Rating | Ahrefs public DR API (free) | Monthly |
| Links Google actually counts | Search Console → Links report | Monthly, once reconnected |
| Local pack position for "supermarket Marsfield", "bottle shop Marsfield", "grocery Macquarie Park" | OpenRush `inspect_serp` | Fortnightly |
| GBP calls / direction requests / website clicks | Google Business Profile Insights | Monthly |

Realistic expectation: DR will move from 0 to somewhere in the 5–15 range after 15–25 genuine local links.
That is normal and fine. The commercial return comes from the local pack and the citations, not from DR.

---

## Rules of engagement

- **Never buy links**, exchange links reciprocally at scale, or accept "guaranteed DR 90 placement".
  Google's link-spam policies treat paid link placement as a violation, and a site with 0 links that
  suddenly acquires hundreds is the easiest pattern in the world to detect.
- **One link per domain is enough.** Breadth of distinct referring domains beats repeat links.
- **Anchor text:** mostly brand (`Trafalgar Supermarket & Cellars`) and natural phrases
  (`our local supermarket in Marsfield`). With 0 existing anchors, a sudden run of
  `supermarket Marsfield` exact-match anchors is a visible footprint.
- **Alcohol advertising:** the bottle shop side is regulated. Keep links and content clear of anything that
  could read as promoting excessive consumption or targeting minors — which rules out most student-facing
  liquor promotion at Macquarie University. Pitch MQ on the *grocery* side.
- **Log everything** in `targets.csv`. An untracked outreach list becomes a duplicate-contact problem by
  week three.
