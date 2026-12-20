# SPIRITHAUS — Competitor gap analysis

**Date:** 2026-12-20
**Market:** Australia (OpenRush rejects sub-country values, so NSW cannot be isolated)
**Owner:** Agent B (keyword/architecture) — see STATUS.md for the note on agent labelling

---

## 1. What this document is, and is not

This is a **feature, content and trust-signal gap analysis** built from observable public
pages. It is **not a keyword gap analysis**, because no keyword data source was reachable.

A keyword gap requires volume and ranking data. All four candidate sources failed:

| Source | Result | Evidence |
|---|---|---|
| Google Search Console | **NOT AVAILABLE** | `Service account key file no longer exists at "/root/.config/search-console-mcp/service-account.json"` |
| Bing Webmaster Tools | **NOT AVAILABLE** | `No bing accounts found. Please run setup.` |
| Ahrefs | **NOT AVAILABLE** | Connected, but plan is `Free`, `units_limit_workspace: 0`. Only `public-domain-rating-free` works; no keyword, volume or ranking endpoints for this domain. |
| OpenRush | **NOT AVAILABLE** | Tools exist and need no connection, but `inspect_domain`, `discover_competitors` and `inspect_backlinks` all returned **HTTP 402 Insufficient credits**. |

OpenRush is the one that could be fixed cheaply: it offers `compare_keyword_coverage`
(a true keyword gap), `discover_competitors`, `inspect_search_visibility` and
`compare_backlink_gap` against the live search index. **It needs credits, which is a
spend, so it was not topped up — that is an owner decision (see OWNER_DECISIONS.md).**

No volume, difficulty, ranking or traffic figure appears anywhere below. None was
available, and none has been estimated.

---

## 2. Competitor set, and how it was derived

Found by two public searches for Australian online spirits retailers, not chosen from
memory. Chains (Dan Murphy's, BWS, Liquorland, First Choice) are excluded as peers —
they are the ranking ceiling, not a reachable comparison for a 377-SKU independent.

| Competitor | Basis | Why it is a peer |
|---|---|---|
| `barrelandbatch.com.au` | **Page fetched and parsed** | Sydney + Melbourne stores, premium spirits, Shopify. Closest direct peer. |
| `thedrinksociety.com.au` | **Page fetched and parsed** | Premium/rare/collectable spirits, Shopify, family-owned independent. |
| `thewhiskylist.com.au` | **Page fetched and parsed** | Category leader for whisky in Australia. |
| `kentstreetcellars.com.au` | Search snippet only | Sydney (Kent St), premium spirits. |
| `paulsliquor.com.au` | Search snippet only | High-volume online liquor, strong review positioning. |
| `mybottleshop.au` | Search snippet only | 15,000+ SKUs, pure e-commerce. |

Claims from **search snippets are labelled as such** and were not treated as verified.
Direct `curl` to all six hosts was refused by this session's network policy
(`connect_rejected, HTTP 403`), so the three verified competitors were read through
Firecrawl, which is an allowed host. Hosts were not probed to find which would respond.

---

## 3. Verified competitor facts

### barrelandbatch.com.au — `/policies/shipping-policy`, HTTP 200
- Ships **Australia-wide** via Australia Post.
- $12.50 flat Eastern States metro; $15.50 Perth/Tas/mainland regional; $25.90 over 30kg; $51.95 over 100kg.
- **Free delivery over $250**, excluding bulk.
- Dispatch same business day before 1pm.
- Adult 18+ must accept; **no parcel lockers**; VIC first orders must be signed for.
- Publishes **exact restricted postcodes**, incl. **all of NT**.
- Collection page (`/collections/whisky`, HTTP 200): `Organization` + `BreadcrumbList` JSON-LD, H1 `Collection: Whisky`, below-fold SEO copy naming Sydney/Brisbane/Melbourne/Adelaide, and a **"KEEP EXPLORING" cross-collection module** linking Beer / Non-Alc / Wine.
- **No review or rating signal** on the collection page.
- **Runs editorial** at `/blogs/news` — buying guides, glassware guides, brand news.

### thedrinksociety.com.au — homepage modules, HTTP 200 (shipping page is a 404)
- **Free shipping over $248.99 "to most of Australia"**.
- **Same-day delivery, Melbourne metro only**, order before 2pm, delivered 6–9pm weekdays.
- **Every order insured at no extra cost** — an explicit trust promise.
- `Organization` JSON-LD carries a **full `PostalAddress`** (West Footscray VIC 3012) **and a `telephone`**.
- Note: `/pages/shipping` returns **404** while homepage modules still link to it — their defect, not ours.

### thewhiskylist.com.au — homepage, HTTP 200
- Positions as "Australia's largest online whisky store".
- **Free-to-join membership** with member pricing, tastings and new-release access.
- **Real customer reviews**: named reviewers with dates (Nov 2026 entries), an "Add a review" control, and a public `/reviews` hub.
- **`/guides/` editorial**, including ranked top-10 lists.
- `Organization` + `WebSite` JSON-LD.

---

## 4. The gaps

Ranked by commercial weight. Each states what is verified, and who must decide.

### G1 — Delivery reach: NSW-only vs Australia-wide (**largest commercial gap**)
SPIRITHAUS delivers to **NSW only**. Both verified peers ship Australia-wide.
This caps the addressable market at roughly a third of the country and makes every
non-NSW ranking commercially worthless even if won.

**This is very likely a deliberate licence-scope decision, not an oversight.** NSW
packaged liquor licence LIQP700301260 governs what may be supplied and where.
**No change is proposed.** Interstate supply is a licensing and tax question for the
owner and their adviser, not an SEO change, and nothing in this project should be read
as advice to start it. Recorded because it frames every other opportunity.
→ **Owner + licensing adviser. Not actionable by this project.**

### G2 — No customer reviews anywhere (**largest fixable trust gap**)
SPIRITHAUS publishes **no ratings or reviews on any of 377 products**. The Whisky List
publishes named, dated reviews and solicits more.

Reviews are the one trust signal here that a competitor demonstrably invests in and
SPIRITHAUS has none of. They also feed `aggregateRating`, which SPIRITHAUS cannot
currently emit.

**No reviews were invented, and none will be.** Fabricated ratings would breach the
brief, Australian Consumer Law and Google's structured-data policy. The only legitimate
route is collecting genuine post-purchase reviews, which needs an app — i.e. **a spend
requiring approval**. Until real reviews exist, `aggregateRating` markup must stay absent.
→ **Owner decision: approve a review app, or accept the gap.**

### G3 — 250 of 377 offers carry no GTIN or MPN
Already recorded in `technical_audit.md`. It matters competitively because it is the
main blocker to any future product-feed or shopping surface.
**Values were not invented.** Per the brief, alcohol listings, feeds and ads were **not**
enabled. GTINs must come from the owner's supplier data.
→ **Owner supplies data. No markup change until then.**

### G4 — Organization identity is weaker than a verified peer's
The Drink Society emits one `Organization` node with a full postal address and phone.
SPIRITHAUS emits **two disconnected nodes** — `Organization` (no `@id`, so `sameAs`
never attaches to the licensed entity) and `LiquorStore` — and **publishes no phone
number on any of 486 pages**.

The `@id` graph-linking fix is safe, free and reversible, but is a **theme change** and
is therefore **blocked on theme access**. A phone number cannot be invented: no number
is published anywhere on the site, so there is nothing to cite.
→ **Fix blocked on theme access. Phone number is an owner decision.**

### G5 — No cross-collection internal linking module
Barrel & Batch ends collection pages with a "KEEP EXPLORING" module linking sibling
collections. SPIRITHAUS collection pages have no equivalent, so crawl depth and
discovery between its 41 collections rely on primary navigation alone.
SPIRITHAUS's collection **copy** is already strong — all 41 have specific, accurate SEO
titles and descriptions — so this is a linking gap, not a content gap.
→ **Theme change. Blocked on theme access.**

### G6 — No shipment-protection promise
The Drink Society insures every order free and says so prominently. Glass in transit is
a real objection in this category. SPIRITHAUS's delivery page is accurate and detailed
but makes no equivalent promise.
**Not implemented:** stating cover that does not exist would be a false claim.
→ **Owner decision: a commercial undertaking, not a copy change.**

### G7 — Entry delivery fee sits above a verified peer
SPIRITHAUS charges **$15 / $20 / $25** by NSW zone, free over $250. Barrel & Batch
charges **$12.50** flat to eastern-states metro, free over $250.
The free-shipping threshold is competitive ($250 vs $250 and $248.99). The **entry fee
is $2.50 higher** than the peer's metro rate.
→ **Owner decision: pricing, not SEO.**

---

## 5. Where SPIRITHAUS is already at or ahead of parity

Stated because a gap analysis that lists only deficits misleads.

- **Product structured data: 377/377** carry `Product` + `Offer` + `Brand` + `BreadcrumbList`, with **0 price mismatches and 0 availability mismatches** against live data, and **0 JSON-LD parse errors across 486 pages**. Barrel & Batch's collection page carries `Organization` + `BreadcrumbList` only.
- **Collection SEO: all 41** collections have specific, accurate titles and descriptions. Barrel & Batch's whisky H1 is the generic `Collection: Whisky`.
- **Technical hygiene:** 0 missing titles, 0 duplicate titles, 0 missing H1s, 0 multiple-H1 pages, 0 missing canonicals, 0 erroneous robots directives, 0 broken internal links.
- **Delivery transparency:** the delivery page correctly separates same-day *dispatch* from delivery and states the 5am–11pm licence condition — more precise than the peers read here.
- **Mobile Lighthouse SEO: 100/100 and CLS 0** on all five templates tested.

### Editorial is parity, not advantage — correcting an earlier assumption
SPIRITHAUS has **32 articles, 774–2,071 words, all with author and dates, 0 missing alt
text, 0 thin**. That is genuinely good.

But **Barrel & Batch runs `/blogs/news`** with comparable buying and glassware guides,
and **The Whisky List runs `/guides/`** with ranked lists. I had provisionally treated
SPIRITHAUS's editorial as a differentiator; **the evidence says it is table stakes**.
It should be maintained, not expanded on the assumption that it is a lead.

This is also why **no new guide articles were written**: the existing 32 are already
sound, and adding volume for its own sake is the mass-content pattern the brief forbids.

---

## 6. What would sharpen this

The honest limit: this compares **features and trust signals**, which the search index
does not have to agree with. It cannot say which queries SPIRITHAUS loses, where, or
how much demand sits behind them.

Topping up OpenRush would answer that directly — `compare_keyword_coverage` against the
three verified peers, plus `inspect_search_visibility` and `compare_backlink_gap`.
At the listed costs a first pass is roughly **120–150 credits**. That is a spend, so it
needs approval before anything is run. Restoring the Search Console service-account key
costs nothing and would give real query data for this site — **that is the cheapest and
highest-value unlock available.**
