# Independent closure review

A review of this project's own deliverables, done as a check on them rather than a
restatement. It corrects three of my earlier conclusions and names what is genuinely left.

## Research versus optimisation — answered directly

You warned against confusing completing keyword research with implementing keyword
optimisation. Fair warning, so here is the honest position.

`keyword_map.csv` flagged **7 pages whose title does not target its primary query theme**,
and 33 PARTIAL. That reads like 40 title rewrites waiting to be implemented.

**I reviewed all 7. Every one is a false positive.**

| URL | Why it flagged | Verdict |
|---|---|---|
| `/policies/shipping-policy` | Empty title | **404** — unconfigured policy slot, already documented. No page exists to optimise. |
| `/policies/contact-information` | Empty title | **404** — same |
| `/policies/legal-notice` | Empty title | **404** — same |
| `/collections/frontpage` | Theme read as "Home page" | Shopify system collection, **canonicals to `/`** (verified). Correct as-is. |
| `/blogs/news` | Theme read as "News" | Title is *"Spirits & Wine Guides — Whisky, Gin, Tequila"* — **better** than the blog's internal name. |
| `/collections/gifting` | Theme read as "Gifting" | Title *"Gift Bottles \| Whisky, Gin & Champagne"* — targets gift intent correctly. |
| `/collections/premium-collabs` | Theme read as "Premium & Collabs" | Title *"Bar Collaborations \| Maybe Sammy Cocktails"*. Collection holds **9 Maybe Sammy bottles out of 10**. The title is more accurate than the collection's own name. |

**The flag is unreliable, and that is a defect in my artifact, not the site.** It compared
each title against the collection or blog *name*, which is an internal label, not a query
theme. Where a title was written well it diverged from the internal name and got flagged
for it. The PARTIAL rows will contain the same bias.

**The honest conclusion: title-level keyword optimisation on this store was already in
good shape before this project began.** 0 missing titles, 0 duplicates, 449/489 cleanly
on-theme, and the apparent exceptions are better than the labels they were measured
against. There were no title rewrites worth making, so none were made. That is not
unimplemented work — it is work that did not need doing.

**What that leaves unimplemented is structural, not textual**: brand and distillery landing
pages, `ItemList` on collections, and facet-driven landing surfaces. All need theme access.

## Three of my own conclusions, corrected

| Earlier conclusion | Corrected |
|---|---|
| "532 of 532 product images have empty alt text" | **False.** `/products.json` returns null `alt` for every image. Alt text is present, descriptive and rendering. |
| "250/377 offers lack GTIN/MPN" | Count stands, **cause was wrong**. `gtin13` is emitted correctly wherever a barcode exists. It is a barcode **data-entry gap**, not a markup defect — no template work needed. |
| Competitor benchmark: "SPIRITHAUS exposes only 4 facets" and "Category facet shows raw taxonomy codes" | **Both false.** Eight crawlable facet groups, more than Kent Street Cellars; the `fb-…` codes are script data, never user-visible. |

Four measurement artefacts were caught before publication and logged in `qa_results.md`.
Each would have been reported as a site defect if it had not been checked: the Lighthouse
`errors-in-console` false positive, a self-inflicted HTTP 429, `/products.json` null alt,
and untracked inventory reading as zero stock.

## Deliverables — verdict

| Artifact | Verdict |
|---|---|
| `url_inventory.csv` (489 rows) | Sound. 486×200, 3×404, all 404s explained. |
| `page_plan.csv` (489 rows) | Sound; every URL carries an action or a justified no-change. |
| `keyword_map.csv` (489 rows) | **Usable with a caveat.** Intent and cluster assignment sound; the `title_targets_primary_theme` column is biased and should not be actioned without the review above. Demand columns correctly NOT AVAILABLE throughout. |
| `product_change_manifest.csv` (377 rows) | Sound and current. |
| `competitor_gap.md` | Sound after Part 2's three self-corrections. No rankings or volumes claimed for anyone. |
| `technical_audit.md`, `qa_results.md` | Sound; carry their own corrections. |
| `release_manifest.md` / `rollback.md` | R-005 … R-011, each with a tested revert. |
| Production changes | 7 changesets, every one re-verified live. Zero writes to price, stock, SKU, variant, tax, payment, checkout, customer data, redirects, robots.txt, sitemap, noindex or theme. |

## Outstanding high-value opportunities, ranked

**Free, unblocked, needs only your decision:**

1. **Chivas Regal 12 duplicate — $59.99 vs $76.99 on two live URLs.** The most urgent item
   on this list and a trust defect, not just an SEO one. Decision #18.
2. **Barcode data entry** for the products missing it. Closes the GTIN gap with no template
   work — the markup already handles it. Best value-per-dollar item in the project.
3. **Photograph the eight bottles** at Trafalgar Cellars. Also resolves the Tequila Blu
   expression and the Patrón XO volume from the rear label. Decisions #16, #19, #20.
4. **Remove the stray `duplicate-do-not-publish` tag** from the two 1L products. Decision #18b.

**Blocked on theme access** — all eight specified in `permissions_restore.md`: homepage
LCP, mobile performance, the 1.01:1 contrast failure, heading order, `producer` facet
label, `Organization` `@id`, `ItemList`, postcode table.

**Blocked on money, not authorised and not purchased:** reviews platform (the single
largest competitive gap — every benchmarked competitor has reviews and SPIRITHAUS has
none), OpenRush credits.

**Not achievable here, and not claimed:** rankings, search volumes, keyword difficulty,
traffic, conversion, Core Web Vitals field data. No such figure appears anywhere in this
pack, for SPIRITHAUS or any competitor.

## What this project did not do

It did not improve rankings, traffic, indexation or revenue, and no such claim is made
anywhere. Those take time and were explicitly excluded as acceptance gates. The 48-hour
frame is a work plan, not elapsed time. No parallel specialist agents ran for the original
analysis — the agent letters in early artifacts are ownership labels only. Two genuine
subagents ran later, for imagery sourcing and competitor benchmarking, and both are
identified as such with their errors corrected in the open.
