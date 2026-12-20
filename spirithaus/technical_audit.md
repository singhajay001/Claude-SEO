# Technical SEO audit — SPIRITHAUS

Crawl 2026-12-20. 489 URLs requested, **486 × HTTP 200**, 3 × HTTP 404 (unconfigured Shopify
policy slots — correct behaviour, not broken links). Crawler identified itself as
agent-initiated per the store's own `/agents.md`.

## Headline: the technical baseline is strong

The brief anticipated widespread metadata and canonical problems. They are not there. Measured:

| Control | Result | Verdict |
|---|---|---|
| Missing `<title>` | **0 / 486** | PASS |
| Duplicate `<title>` strings | **0** | PASS |
| Missing meta description | **5 / 486** (3 are 404s, 1 is `/collections/all`, 1 is `/search`) | PASS |
| Duplicate meta descriptions | **1 pair** (two Absolut vodka variants) | PASS |
| Pages with 0 `<h1>` | **0** | PASS |
| Pages with >1 `<h1>` | **0** | PASS |
| Missing canonical | **0** | PASS |
| Canonical ≠ self | **1** (`/collections/frontpage` → `/`, correct) | PASS |
| Erroneous `noindex` / `X-Robots-Tag` | **0** | PASS |
| Broken internal links introduced | **0** | PASS |
| Pre-existing broken internal links | **0 found** | PASS |
| Images missing alt in main content | **0** across all articles | PASS |

Title length 22–76 chars (avg 57); 66 exceed 65. Meta length 82–320; 150 exceed 160. Both are
rendering heuristics, not Google limits, and the copy is specific and accurate, so no
mechanical trimming was done.

## Catalog reconciliation — fully closed

| Source | Count |
|---|---|
| Shopify `productsCount` | **437** |
| → `status:active` | **377** |
| → `status:draft` | **60** |
| → `status:archived` | 0 |
| `sitemap_products_1.xml` | **377** |
| `/products.json` (published) | **377** |
| Product URLs crawled 200 | **377** |

437 = 377 + 60. The 60 drafts are correctly excluded from the sitemap. **No discrepancy.**
The homepage's "258 items" referenced in the brief is a front-end display figure, not a
catalog count.

Collections: 41 in Admin = 41 in sitemap = 41 crawled (+ `/collections/all`). Pages: 29 = 29.
Articles: 32 + 1 blog index.

## Structured data

Rich and, where checked against live data, **accurate**.

- **377/377 products** carry `Product` + `Offer` + `Brand` + `BreadcrumbList`.
- **Offer accuracy vs live `products.json`: 0 price mismatches, 0 availability mismatches** across all 377. Offers carry `priceCurrency` AUD, `itemCondition`, `sku`, and `seller` linked by `@id` to the store node.
- `PeopleAudience` with `suggestedMinAge: 18` sitewide and per product — appropriate for the category.
- `FAQPage` on delivery and region pages; `Article` on all 32 posts; `WebSite` + `SearchAction` on the homepage.
- **206 distinct brands**, all real producers.

### Defects found

1. **`Organization` and `LiquorStore` are two disconnected nodes for one business.**
   `LiquorStore` has `@id … #store`, the licence `identifier`, the premises address and
   `areaServed`. `Organization` has `sameAs` (Facebook, Instagram, YouTube) and `logo` — but
   **no `@id`**, so the social profiles and the licensed-entity facts never resolve to the
   same entity. Consolidating them is low-risk and theme-only. **BLOCKED — no theme access.**
2. **23 products list the 256×256 site icon as a product image** — 8 have *only* that
   (no genuine photograph; see `OWNER_DECISIONS.md` §2), 15 carry it as an extra gallery
   image behind a correct `featuredMedia` (§8).
3. **250 offers carry no GTIN or MPN.** Recommended, not required. Not invented. **Denominator corrected 2026-12-20:** this was written as "250/377", but 377 was the product count. The offer count is **408**, and the page-level figure is **221 of 376 pages emitting no `gtin13`**. Re-measured against all 376 live pages; see `STATUS.md` and the worksheet at `data/barcode_gap_by_supplier.csv`.

### Verified, not a defect

`LiquorStore` markup naming **Trafalgar Cellars of Marsfield, Marsfield NSW 2122** with licence
**LIQP700301260** was checked against independent sources (the business's own published
channels and a third-party business directory) and is **genuine**. The store's own
`/pages/delivery` states the relationship explicitly: *"selling under NSW packaged liquor
licence LIQP700301260, held by Trafalgar Cellars of Marsfield."* The differing Shopify shop
record address (Box Hill NSW 2765) is an administrative address, not a contradiction. **No change made.**

## robots.txt and sitemaps

Shopify defaults, unmodified, correct. `sort_by`, `+`/`%2B` and multi-`filter` parameter
patterns are disallowed — which is the right call for faceted duplication. Sitemap index
resolves to 6 child sitemaps including `sitemap_agentic_discovery.xml` → `/agents.md`
(Shopify's UCP/agent-commerce discovery). **Nothing changed.**

## Region-page duplication

13 region pages, 686–1,080 words each — substantial, not doorway pages. Pairwise 8-gram
Jaccard:

| Pair | Overlap |
|---|---|
| Newcastle-Hunter ↔ Wollongong-Illawarra | 0.338 |
| Central West ↔ Wollongong-Illawarra | 0.334 |
| Central West ↔ Newcastle-Hunter | 0.322 |
| Central Coast ↔ Wollongong-Illawarra | 0.320 |
| Central Coast ↔ Central West | 0.320 |
| *(12 further pairs 0.18–0.25, all Sydney-metro)* | |

The four **regional** (non-metro) pages cluster at 0.31–0.34 because they share the same
Australia Post handover terms — which is honest, since the service genuinely is identical.
The Sydney-metro pages sit lower (0.18–0.25) and carry genuinely local detail (towers and
concierges, one-way terraces, long driveways). **No consolidation recommended.** Differentiating
the four regional pages with locality-specific substance would be preferable to merging them,
and neither action should be taken without Search Console data to show which pages earn impressions.

## Performance — see `baseline_metrics.md`

## Age verification

The storefront serves full content to crawlers without an interstitial blocking indexation;
`PeopleAudience suggestedMinAge 18` is declared in structured data and the 18+ legal notice
appears sitewide. Consistent with Google's intrusive-interstitial guidance. **Nothing changed —
no age control was weakened, bypassed or cloaked.**

---

## Addendum — 2026-12-20, product image re-classification

Re-ran the product image audit against a freshly fetched `products.json` (377 products, matching
the sitemap and the earlier count) to confirm the published figures before building
`data/product_change_manifest.csv`.

### The two classifiers disagreed, and the disagreement was informative

| Classifier | Clean | Icon as extra gallery image | Icon only, no photograph |
|---|---|---|---|
| By image **dimension** (256×256) | 347 | 19 | 11 |
| By icon **filename** (`icon-256-256-true`) | **354** | **15** | **8** |

The filename test is authoritative and **reproduces the figures already published** — the counts
in `final_report.md`, `page_plan.csv` and `OWNER_DECISIONS.md` are correct and were not revised.

The dimension test was over-counting because **31 images are 256×256 but only 27 are the icon**.
The other 4 are named after the actual product (`glenfiddich-12-year-old.png`,
`chivas-regal-18.png`, `benriach-the-original-ten.png`, `jameson-black-barrel.png`), plus
`lagavulin-16-year-old-2.png`, `hakushu-12-year-old-3.png` and `yamazaki-12-year-old-3.png` as
secondary gallery images.

### New finding: 3 products whose only photograph is 256×256

A real defect sitting underneath the icon problem, and distinct from it.

| Handle | Price | In stock | Largest image |
|---|---|---|---|
| `glenfiddich-12-year-old` | $79.99 | yes | 256×256 |
| `chivas-regal-18` | $129.99 | yes | 256×256 |
| `benriach-the-original-ten` | $99.99 | yes | 256×256 |

These have a genuine product photograph — it is simply far too small for a product page.
**Nothing was generated, substituted or upscaled.** Recorded as decision 12.

### New finding: blog index H1 is generic

`/blogs/news` renders `<h1>News</h1>` while its SEO title —
*"Spirits & Wine Guides — Whisky, Gin, Tequila | SPIRITHAUS"* — targets the theme well. The H1
derives from the Shopify blog title, so renaming it would also change navigation labels.
**Proposed, not applied.**

Found by the `title_targets_primary_theme` check in `data/keyword_map.csv`, which flagged 7 of
489 URLs. The other 6 are benign: 3 are the unconfigured policy slots that 404, and 3 are
synonym cases (`Gifting`/`Gift Bottles`, `Premium & Collabs`/`Bar Collaborations`,
`frontpage` which canonicalises to `/`).

### Products written

**Zero.** No price, SKU, stock, variant, image, title, description or metafield was written on
any of the 377 products. `data/product_change_manifest.csv` records
`fields_written_by_this_project = NONE` on every row, and price, SKU, stock and variant counts
were re-verified unchanged against live data.

---

## Addendum — image alt text audit (2026-12-20)

**Verdict: no defect. Alt text on this store is well maintained.** Recording the audit
anyway, including a wrong turn of my own, because the wrong turn is reproducible and the
next person should not repeat it.

### The false alarm

An audit run against the public `/products.json` endpoint reported **532 of 532 product
images with empty alt text**. That number is wrong and must not be quoted.

**`/products.json` does not populate the `alt` field.** It returns null for every image
regardless of what is actually set. The "532 missing" was an artefact of the data source,
not a property of the site. Any alt-text audit built on `products.json` will produce the
same false result.

### What is actually true

Checked against the Shopify **Admin API**, which is authoritative, and then against the
**rendered live HTML**:

| Product | Media | Alt text |
|---|---|---|
| `karu-savannah-gin` | 5 | All 5 descriptive, e.g. "Karu Savannah Gin 700mL bottle with cheetah label illustration by Heng Design" |
| `glenfiddich-12-year-old` | 1 | "Glenfiddich 12 Year Old Single Malt Whisky" |
| `starward-two-fold` | 1 | Descriptive (corrected — see below) |

Three of those alt strings were then grepped out of the live `/products/karu-savannah-gin`
HTML and **all three were found**, confirming the theme renders gallery alt rather than
discarding it.

### The 40 "empty alt" images in the live sample are correct

A 12-page live sample found 78 CDN `<img alt>` attributes: 38 descriptive, 40 empty, 0
filler. The 40 empty ones resolve to **related-product carousel thumbnails** —
`karu-halo-scorched-salt`, `karu-rested-morita`, `morita-hot-agave`,
`morita-pineapple-mint-hot-sauce`. These sit inside links whose visible text already names
the product, so an empty `alt` on the thumbnail is the **correct** accessibility
treatment: it prevents a screen reader announcing the same product name twice. Filling
these in would make the page worse, not better.

**Do not "fix" these.**

### Coverage limit, stated honestly

Alt text was verified on **3 products via the Admin API and 12 products via rendered
HTML**, not all 377. Full catalogue coverage is **not verified**. What is established is
that alt text is being set, is descriptive where set, and renders correctly — not that
every one of the 532 images has it. No evidence of a gap was found in the sample.

### One real fix

`starward-two-fold` media alt still read "Starward Two-Fold **Double Grain** Whisky,
700mL" after the R-008 title correction. That inconsistency was mine, introduced by
changing the title without the alt. Corrected via `fileUpdate` and **confirmed live** —
see R-009.

---

## Addendum — closure review findings (2026-12-20)

Three findings from the independent closure review. **Two are corrections to my own
earlier conclusions.** None was acted on without verification.

### 1. NEW — duplicate product URLs, one with a live price conflict

Three ACTIVE products carry the tag `duplicate-do-not-publish`. The tag is being ignored:
all three are published and live. Checked each against its apparent counterpart.

**A genuine duplicate, and the most serious finding of the review:**

| Handle | SKU | Price | Status |
|---|---|---|---|
| `chivas-regal-12` | `SH-SCW-CHIVAS-REGAL-12-700` | **$59.99** | ACTIVE |
| `chivas-regal-12-year-old-blended-scotch-whisky-700ml` | `SH-WHY-CHIVAS-REGAL-12-700` | **$76.99** | ACTIVE, tagged `duplicate-do-not-publish` |

Same bottle, same 700 mL volume, **two live URLs, a $17.00 price difference**. This is
worse than a duplicate-content problem: a customer can reach either page and see a
different price for the same product. It is a trust and conversion defect first and an SEO
defect second, and the two URLs also compete against each other for the same query.

**The other two are NOT duplicates — the tag is wrong:**

| Handle | Volume | Price |
|---|---|---|
| `jim-beam-white-label` | 700 ml | $52.99 |
| `jim-beam-white-label-bourbon-1l` | **1 L** | $86.99 |
| `jack-daniels-old-no-7` | 700 ml | $64.99 |
| `jack-daniels-old-no-7-tennessee-whiskey-1l` | **1 L** | $108.99 |

Different volumes at proportionate prices — these are legitimate separate products that
have been mislabelled `duplicate-do-not-publish`. The tag should probably come off rather
than the products coming down.

**Not actioned.** Unpublishing or merging products needs approval, which owner decision #2
explicitly withheld. Escalated as decision #18.

### 2. CORRECTION — the GTIN gap is a data gap, not a markup defect

Earlier finding: *"250/377 offers lack GTIN/MPN."* The count stands, but the **cause was
not established** and the implied fix was imprecise.

Verified on live pages: **`gtin13` is emitted correctly at both product level and offer
level wherever a barcode exists on the variant** — confirmed on `monkey-shoulder`,
`don-julio-blanco` and `amrut-fusion`. `canadian-club-lemon-crush` emits no `gtin` purely
because its two variants have **no barcode entered** (`barcodes: { nodes: [] }`).

So the theme and schema are doing their job. **The gap is missing barcode data in Shopify,
nothing else.** Entering barcodes closes it with no template work. Notably, **all eight
photography-blocked products already have barcodes** — see `photography_register.md`.

### 3. CORRECTION — zero inventory quantities are not out-of-stock

An audit of inventory would report that the large majority of ACTIVE products have
`inventoryQuantity: 0` while `availableForSale: true` and schema says `InStock`. That
reads like a serious availability-mismatch problem. **It is not.**

`inventoryItem.tracked` is **`false`** on every zero-quantity variant checked
(`lagavulin-16-year-old`, `patron-xo-cafe`, `tequila-blu`,
`sheep-dog-peanut-butter-whiskey-700ml`) and **`true`** on every variant carrying a real
quantity (`don-julio-blanco` 13, `canadian-club-lemon-crush` 10 and 3).

When inventory is untracked, `inventoryQuantity` is **meaningless** — it reads 0 whatever
is on the shelf — and `InStock` is the correct and honest value. There is no mismatch and
nothing to fix. Logged as measurement artefact #4.

The one genuine observation: because most of the catalogue is untracked, `InStock` is
published unconditionally and will never go false. That is a stock-accuracy risk over time
rather than a present error, and changing inventory tracking is off-limits without
approval.
