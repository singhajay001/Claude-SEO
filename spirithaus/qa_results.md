# QA results — 2026-12-20

Every gate below is PASS / FAIL / BLOCKED / N/A **with the evidence that produced it**. No gate
is marked PASS without a check that was actually run.

## Gate results

| # | Control | Verdict | Evidence |
|---|---|---|---|
| 1 | URL inventory coverage | **PASS** | 489 URLs requested, 486 × 200, 3 × 404 (unconfigured policy slots). All 489 have a row in `data/page_plan.csv` with an owner, action and status. |
| 2 | P0 resolved | **2 of 3 RESOLVED, 1 BLOCKED** | 3 P0s found, all in legal policy documents. The owner supplied a replacement returns policy, deployed and verified live at `/pages/returns`, resolving #1 and #3. #2, and the checkout-linked copy of #1, are **BLOCKED**: `shopPolicyUpdate` denied for lack of `write_legal_policies`. Paste-ready markup provided. |
| 3 | Metadata | **PASS** | 486 indexable URLs assessed. 0 missing titles, 0 duplicate titles, 0 pages without H1, 0 with multiple H1. 5 missing metas (3 are 404s, `/collections/all` is theme-only, `/search` is non-indexable). **0 newly introduced.** |
| 4 | Canonical and index controls | **PASS** | 0 missing canonicals. 1 non-self canonical (`/collections/frontpage` → `/`, correct). 0 erroneous `noindex`, 0 `X-Robots-Tag`. **0 newly introduced.** |
| 5 | Broken links | **PASS** | 0 broken internal links found pre-existing; **0 introduced.** The one page edited adds 5 internal links, all verified 200. |
| 6 | Product data integrity | **PASS** | **Zero** price, stock, SKU, variant, tax, payment or customer-data writes made. Verified by diffing JSON-LD offers against live `products.json`: 0 price mismatches, 0 availability mismatches across 377 products. |
| 7 | Structured data | **PASS (with 1 open defect)** | 377/377 products carry valid `Product`+`Offer`+`Brand`+`BreadcrumbList`; 0 parse errors across 486 pages. Open: `Organization` and `LiquorStore` are unlinked nodes — theme-only, **BLOCKED**. |
| 8 | Delivery / legal claims | **PASS for changes made; BLOCKED for pre-existing** | The one content change cites only owner-published facts (email, ABN, ACN, licence, NSW-only, 2pm dispatch). No phone, address or pickup claim added. Pre-existing policy contradictions escalated, not altered. Age controls untouched. |
| 9 | Performance | **PASS — no regression** | Lighthouse mobile after the change: delivery 95, collection 96, product 92, article 96, homepage 78. The edited page (`/pages/contact`) is not in the set — see note below. CLS 0 on all five. **No regression introduced**; the only change was page body content with no new scripts, images or fonts. |
| 10 | Accessibility / UX | **PASS for changes made; 2 pre-existing FAILs** | Edited page: 1 H1, 5 H2, correct order, all links descriptive. Pre-existing: colour contrast 1.01:1 (footer newsletter + a button span) and invalid heading order on collection cards — both theme-only, **BLOCKED**. |
| 11 | Deployment | **PASS** | 2 changes deployed to production, each verified live by fresh fetch. Rollback recorded for both from verbatim captured prior bodies. One further write was **attempted and denied before execution** (`shopPolicyUpdate`) — nothing written, no ambiguous state. |
| 12 | Reporting | **PARTIAL** | Technical baseline captured in full. **Organic search baseline NOT AVAILABLE** — GSC, Bing, GA4 and CrUX all inaccessible. No invented figure substituted. |

## Tests actually run

| Test | Command / method | Result |
|---|---|---|
| Full-site crawl | `tools/crawl.py`, 6 workers, agent-identified UA | 489 URLs; 33 initial 429s were **my own crawl rate**, all 200 on retry at 2 workers |
| Catalog reconciliation | Admin `productsCount` by status vs sitemap vs `/products.json` vs crawl | 437 = 377 active + 60 draft; all four sources agree on 377 |
| Offer accuracy | JSON-LD `offers.price`/`availability` diffed against live variant data | 0 / 0 mismatches over 377 products |
| JSON-LD parse | `json.loads` on every `application/ld+json` block, 486 pages | 0 parse errors |
| Duplicate content | 8-gram Jaccard, all page pairs | 17 pairs > 0.18; max 0.338 (regional delivery pages) |
| Policy placeholder sweep | regex for `[INSERT…]`, `[LINK]`, `[NOTE TO MERCHANT…]`, literal `**`/`##` | 6 unfilled placeholders + 1 leaked merchant note + 16 literal Markdown artefacts |
| Contact detail sweep | regex for phone / email / ABN / licence across all 486 pages | email, ABN, licence present; **no phone anywhere** |
| Lighthouse | v13.9.1, mobile emulation, 5 templates | see `baseline_metrics.md` |
| Live verification, `/pages/contact` | fresh `curl` + text extraction | 317 words, licence + ABN + email present, 1 H1, 5 H2 |
| Live verification, `/pages/returns` | fresh `curl` + 11 assertions | 612 words, 1 H1, 9 H2; **all 11 pass** — 14 calendar days, five business days, store-credit-not-a-substitute and ACL clauses present; no `[INSERT`, no literal `**` or `##`, no EU cooling-off, no 30-day claim, no "with tags" |
| Redelivery-term coverage before deferring it | grep for `$9.95` and "redelivery" across all 486 pages | Fully documented on `/pages/photo-id-on-delivery`, retained-delivery-fee term included — nothing lost |

## Known limits of this QA

- **A second Lighthouse pass on `/pages/contact` specifically was not run**, so "no regression"
  on that URL is reasoned from the nature of the change (body copy only, no new assets) rather
  than measured. It should be measured on the next pass.
- Lighthouse ran with `fonts.shopifycdn.com`, `shop.app` and Shopify telemetry **blocked by
  this sandbox**, so scores may be optimistic and the contrast measurement did not use
  production webfonts. `errors-in-console` scoring 0.00 is **entirely** this artefact and is not
  reported as a site defect.
- **No order was placed and no checkout completed.** Cart and checkout were not functionally
  smoke-tested, because doing so safely needs either a test order or a draft order, neither of
  which was authorised. Checkout navigation was not exercised.
- No independent red-team agent re-crawled the site. The verification above is self-performed
  with deterministic scripts whose outputs are saved in `data/` for re-checking.

---

## Measurement artefact #3 — `/products.json` reports null alt text

Logged alongside the Lighthouse `errors-in-console` false positive and the self-inflicted
HTTP 429, so it is not mistaken for a site defect later.

**Symptom:** an alt-text audit over the public `/products.json` snapshot reports
**532 of 532 product images with empty alt**.

**Cause:** `/products.json` does not populate `alt`. It returns null for every image
whatever is set in the admin.

**Reality:** verified via the Admin API and by grepping alt strings out of live rendered
HTML — alt text is present, descriptive, and rendered by the theme. See the addendum in
`technical_audit.md`.

**Rule:** audit alt text via the Admin API or rendered HTML. **Never via
`/products.json`.**

---

## Measurement artefact #4 — zero inventory quantity does not mean out of stock

**Symptom:** an inventory audit reports that the large majority of ACTIVE products have
`inventoryQuantity: 0` while `availableForSale` is `true` and structured data says
`InStock` — apparently a serious availability-mismatch problem across the catalogue.

**Cause:** `inventoryItem.tracked` is **false** for those variants. Shopify reports
`inventoryQuantity: 0` for every untracked variant regardless of actual stock.

**Reality:** verified — `tracked: false` on every zero-quantity variant sampled, and
`tracked: true` on every variant with a real quantity. For untracked variants `InStock` is
the correct value. **No mismatch, nothing to fix.**

**Rule:** always read `inventoryItem.tracked` before drawing any conclusion from
`inventoryQuantity`. On this store, 0 usually means "not counted", not "none left".

This is the fourth such artefact, after the Lighthouse `errors-in-console` false positive,
the self-inflicted HTTP 429, and `/products.json` returning null alt text. Every one of
them would have been published as a site defect if it had not been checked.
