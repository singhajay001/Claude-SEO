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

---

# Part 2 — Named-competitor benchmark (owner decision #4)

Owner decision #4 named **Kent Street Cellars, Dan Murphy's, Nicks Wine Merchants and
Bains Liquor** and asked for a benchmark independent of Search Console, identifying
"actionable opportunities rather than simply listing competitor features".

**Method and its limits.** 14 pages fetched in full (JSON-LD read from the rendered page)
plus 6 searches. Claims below are marked **[F]** = a page I read, or **[S]** = a search
snippet only. **No competitor's rankings, search volumes, traffic, Lighthouse scores or
Core Web Vitals were measured — for anyone, including SPIRITHAUS.** Those remain NOT
AVAILABLE for the reasons in Part 1. What follows is a structural benchmark, not a
visibility benchmark. "Search visibility for representative keywords", which decision #4
also asked for, could not be done and is not reported.

**Bains Liquor** resolved to **bainsliquor.com.au** — family-owned, premium spirits,
Australia-wide, on Shopify [F]. A directory listing places it in Guildford NSW with "over
17 years" in the trade [S only — not confirmed on their own site].

Also fetched for context: thewhiskyhub.com.au, hiliquor.com.au.

## Three claims about SPIRITHAUS that did not survive checking

Recording these because the benchmark is only useful if its errors are visible. All three
were checked against SPIRITHAUS's own live `/collections/whisky`.

1. **"SPIRITHAUS exposes only Price, Availability, Category and Country facets."**
   **Wrong — and badly so.** The page exposes **eight** facet groups:
   `producer`, `region`, `style`, `volume_ml`, `category`, `country`, `price`,
   `availability`. That is *more* than Kent Street Cellars' five (Age, Brand, Country,
   Size, Category), and Producer / Region / Style / Volume are exactly the axes a spirits
   buyer wants. **This is a SPIRITHAUS strength, not a gap.** The recommendation to
   "deepen faceting" is withdrawn.

2. **"The Category facet renders raw Shopify taxonomy codes (`fb-1-1-5-9`) instead of
   readable labels."** **Not confirmed.** Those codes exist in the page *source* — inside
   script/JSON data, which is normal Shopify behaviour — but appear in **no visible text
   node and no HTML attribute**. The rendered facet labels are clean: Availability,
   Category, Country, Price, Region, Style, Volume (ml). Nothing to fix.

3. **The claim that SPIRITHAUS's 32 articles are a differentiator** was already corrected
   in Part 1 to *parity*, not advantage. It stays corrected: Kent Street Cellars runs a
   tagged journal and Nicks runs a reference library going back to 2009 [S].

**One real defect the benchmark missed, found while checking it:** the `producer` facet
label renders **lowercase** while all seven others are title case. One-word template fix,
blocked with the rest on theme access.

## Where competitors genuinely have assets SPIRITHAUS lacks

Ranked by commercial value. Effort and dependency stated honestly.

**1. Customer reviews — the one universal gap, and the biggest.**
Kent Street Cellars shows 4.7 from 4,586 reviews site-wide and emits `AggregateRating` on
the product [F]. Dan Murphy's shows 83 reviews with a 1–5 histogram and "88% would
recommend", also with `AggregateRating` [F]. Bains runs a Google Reviews widget [F]. The
Whisky List publishes a dated reviews hub (Part 1). SPIRITHAUS has **none anywhere**, so
377/377 products are ineligible for review stars in the SERP while competitors are
eligible on head terms.
*Needs: money (subscription) + theme access + owner choice of platform.* Unchanged from
Part 1 — this still costs money and is still not authorised.

**2. Repair the Organization / LiquorStore node split; decide on a phone number.**
SPIRITHAUS emits `LiquorStore` with an `@id` and the licence number, plus a second
`Organization` node **with no `@id`** — so the two never resolve to one entity [F]. Nicks
emits a single `OnlineStore` with `@id`, `legalName`, email and two telephone
contactPoints, and repeats it as `seller` inside every Offer [F]. Kent Street Cellars
publishes a landline in JSON-LD [F].
*Low effort. Needs theme access + an owner decision on publishing a phone number* —
tracked as decision #10, and both named premium competitors publish one.

**3. GTIN on 250/377 offers.** Kent Street Cellars emits `gtin`/`gtin13` [F]; Dan
Murphy's and Nicks emit `sku` only [F]. GTIN materially affects product rich results and
free Merchant listings for exactly the branded-bottle queries this catalogue competes on.
*Needs supplier barcode data — owner side. No theme access, no money.* This is the best
value-per-dollar item on the list.

**4. `ItemList` on collections.** Dan Murphy's emits an `ItemList` of ~19 Products on
`/list/whisky` [F]. Kent Street Cellars, Bains and Hi Liquor emit nothing on collections;
Whisky Hub emits only `Organization` [F]. SPIRITHAUS emits `BreadcrumbList` only.
*Low effort, theme access only.* Would put SPIRITHAUS ahead of every specialist in the set.

**5. Distillery / brand landing pages.** Kent Street Cellars runs `/collections/{brand}-range`
with house narratives and a brand-story block on each product page [F]; Hi Liquor runs one
collection per independent bottler [F]; Nicks nests brands six levels deep [F]. SPIRITHAUS
carries `Brand` in product JSON-LD but has no brand landing page.
*High effort (writing), theme access, no money.* The largest genuinely new indexable
surface available.

**6. Postcode-to-zone delivery table.** Kent Street Cellars publishes a zones page and a
live postcode calculator with an explicit dry-zone/RSA refusal message [F]; Barrel & Batch
publishes exact restricted postcodes (Part 1). SPIRITHAUS's $15/$20/$25 zones are not
matched to a published postcode list.
*Low–medium effort, theme access.* The one area where NSW-only focus beats national scale
— Nicks even disclaims "no guaranteed delivery times" [F].

## Where SPIRITHAUS is ahead — do not "fix" these

1. **Technical hygiene is the best in the set.** 0 missing/duplicate titles, 0 H1 problems,
   0 missing canonicals, 0 broken internal links, 0 JSON-LD parse errors across 486 pages.
   Against that: **Dan Murphy's ships "Web site created using create-react-app" as its live
   meta description** on both list and product pages, and serves **two H1s** on
   `/list/whisky` [F]. **Nicks ships empty product meta descriptions and `og:description`**,
   and its homepage H1 is a Google badge widget label [F]. **Bains reuses one site-wide
   meta description** and has whitespace in its `<title>` [F]. Whisky Hub has broken product
   name templates ("…Scotch Whiskyml", an empty `()`) [F].
2. **Product structured data.** Product+Offer+Brand+BreadcrumbList on 377/377, 0 price
   mismatches, 0 availability mismatches. Kent Street Cellars emits **two conflicting
   Product nodes**, one with a malformed image URL [F]. Nicks omits `AggregateRating`
   despite displaying a score [F]. **Bains and Hi Liquor emit no JSON-LD at all** [F].
3. **Machine-readable licence disclosure.** `LiquorStore` carrying licence
   `LIQP700301260`, legalName, PostalAddress, areaServed and an 18+ `PeopleAudience` [F].
   **No competitor fetched publishes a licence number in structured data.** Keep verbatim.
4. **Eight crawlable facet groups** — see correction 1 above.
5. **Per-product merchandiser rationale** and genuine collection copy, cross-linked to
   sub-collections and editorial [F]. No competitor fetched does anything comparable.
   Nicks' nearest equivalent is a 4,690-word published rating methodology [F] — evidence
   the market rewards a defensible house point of view.
6. **Mobile SEO 100/100 and CLS 0** on all five templates, while **Dan Murphy's disables
   pinch-zoom** (`user-scalable=0`, a WCAG 1.4.4 risk) [F].

**Caution on items 1 and 5 together:** marking up first-party merchandiser notes as
`Review` would be a structured-data compliance problem, because they are not customer
feedback. Ship reviews as genuine customer reviews; keep the merchandiser notes editorial.

## Two merchandising calls, no SEO work required

- **Catalogue purity.** Verified on SPIRITHAUS's own `/collections/whisky`: it contains
  **Canadian Club Lemon Crush 4.8% 375mL cans** (single, 6-pack and carton) and **Sheep Dog
  Peanut Butter Whiskey** alongside Lagavulin and Yamazaki [F]. Moving RTDs and flavoured
  liqueurs into their own collections would sharpen both the premium positioning and the
  topical focus. Costs nothing, needs no access — purely a merchandising decision.
- **Scale is not winnable and should not be chased.** 58 whiskies against Kent Street
  Cellars' 1,409 results and Dan Murphy's 693 [F]. The strategy that follows from this
  benchmark is curation, licence transparency, delivery clarity and reviews — not breadth.

## Still NOT VERIFIED

- Every competitor's rankings, volumes, traffic, Lighthouse and Core Web Vitals. Not
  measured for anyone.
- **Bains Liquor:** JSON-LD confirmed absent on the homepage [F]; product page, delivery
  fees, free-shipping threshold, returns window and licence number all unverified.
- **Dan Murphy's:** homepage not fetched; delivery fees unverified; the ID-at-delivery
  requirement is **[S] only**.
- **Nicks:** returns terms, licence number and ABN unverified; one product page only.
- **Kent Street Cellars:** no age-verification requirement appears on its shipping page —
  absence of evidence, not evidence of absence. Blog volume is **[S] only**.
- **Whisky Hub, Hi Liquor:** one page each.
- **Review legitimacy:** review counts and text were read as displayed. Whether any
  competitor's reviews are genuine, or whether its `AggregateRating` matches its review
  set, was not and cannot be verified. Dan Murphy's displays "1-4 of 76 reviews" against a
  schema `reviewCount` of 83 — observed, unexplained.
