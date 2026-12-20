# Release manifest — 2026-12-20

## Deployed to production: 2 changes

### R-001 — `/pages/contact` body

| | |
|---|---|
| **Resource** | `gid://shopify/Page/133326209270` (handle `contact`) |
| **Field** | `body` only |
| **Previous value** | `""` (empty string) — page rendered 10 words: *"Contact / Contact form / Name / Email * / Phone number / Comment / Send"* |
| **New value** | 317 rendered words, 5 × `<h2>`, 5 internal links |
| **Fields NOT touched** | `title` ("Contact"), `handle`, `isPublished` (true), `templateSuffix` ("contact"), all metafields |
| **Mutation** | `pageUpdate(id:, page:{body:})` |
| **userErrors** | none |
| **Verified live** | fresh fetch, HTTP 200, 317 words, licence + ABN + email present, 1 × H1, 5 × H2 |
| **Rollback** | `pageUpdate(id:"gid://shopify/Page/133326209270", page:{body:""})` |

**Why.** The page body was empty while its meta description promised *"Get in touch about an
order, a delivery, a bottle we do not list, or stocking an event."* A licensed liquor retailer
with no published contact detail, business identity or licence disclosure on its contact page is
both a trust gap and a compliance gap.

**Facts used, and their source — every one already published by the owner:**

| Fact | Source on the live site |
|---|---|
| `sales@spirithaus.com.au` | footer, `/pages/delivery`, `/pages/returns`, policies |
| SPIRITHAUS PTY LTD, ABN 97 701 853 483 (ACN 701 853 483) | `/pages/terms` |
| NSW packaged liquor licence LIQP700301260, held by Trafalgar Cellars of Marsfield | `/pages/delivery`, sitewide notice, `LiquorStore` JSON-LD |
| Marsfield NSW 2122 | `LiquorStore` JSON-LD `address` |
| NSW only, Monday–Friday, no interstate | `/pages/delivery` |
| 2pm cut-off for same-day **dispatch** | `/pages/delivery` |
| "business hours, Sydney time" | the page's own existing meta description |

**Deliberately NOT included:** any phone number (none is published anywhere on the site — two
unverified candidates exist, see `OWNER_DECISIONS.md` §8); any street address beyond the
suburb-level premises already in structured data; any click-and-collect or pickup claim; any
response-time commitment beyond the owner's own existing wording.

### R-006 — `/pages/returns` body — owner-supplied Returns & Refunds policy

| | |
|---|---|
| **Resource** | `gid://shopify/Page/133808652534` (handle `returns`) |
| **Field** | `body` only |
| **Previous value** | The earlier authored policy (451 rendered words) — captured verbatim in `data/policy_bodies_before_2026-12-20.json` under `pages_returns_before` |
| **New value** | Owner-supplied policy, 612 rendered words, 9 × `<h2>` |
| **Fields NOT touched** | `title` ("Returns and refunds"), `handle`, `isPublished` (true), `templateSuffix` ("page") |
| **userErrors** | none |
| **Verified live** | 612 words, 1 × H1, 9 × H2; **zero** `[INSERT …]` placeholders, **zero** literal `**`/`##` Markdown, no 30-day claim, no EU cooling-off, no "with tags" |
| **Rollback** | `pageUpdate` with the `pages_returns_before` body |

**Source.** Supplied verbatim by the owner. Rendered as HTML; two changes made to the supplied
text and both disclosed in `OWNER_DECISIONS.md` §1 — the named Delivery and Photo ID policies were
hyperlinked, and the licence number was appended to the SPIRITHAUS PTY LTD line to match the rest
of the site.

### R-002 — `/policies/refund-policy` — **ATTEMPTED AND DENIED**

```
Access denied for shopPolicyUpdate field. Required access: `write_legal_policies` access scope.
```

**Nothing was written.** The policy still carries the old contradictory text, and it is the
version linked from **checkout**. The identical replacement is in
`patches/refund_policy_PASTE_INTO_ADMIN.html` for the owner to paste at
[Settings → Policies](https://admin.shopify.com/store/1312wd-hk/settings/legal).

## Prepared but NOT deployed

| ID | Target | Why held |
|---|---|---|
| R-003 | `/policies/terms-of-service` — `patches/terms_of_service.md` | Same `write_legal_policies` denial. Must be pasted in admin. |
| R-004 | 15 products — remove junk 256×256 gallery image | Multi-record destructive write on records the owner did not name. Needs a yes. |
| R-005 | `/collections/specials` — unpublish while empty | Reversible but changes merchandising behaviour. Owner's call. |

## Blocked by access, diagnosed and ready

| ID | Target | Blocker |
|---|---|---|
| B-001 | Homepage LCP 3.9 s — hero priority, render-blocking, unused JS | theme connector permission |
| B-002 | Colour contrast 1.01:1 — footer newsletter label, button span | theme connector permission |
| B-003 | Invalid heading order on collection product cards | theme connector permission |
| B-004 | Consolidate `Organization` + `LiquorStore` JSON-LD under one `@id` | theme connector permission |
| B-005 | `/collections/all` title and meta description | theme connector permission |

## Not done, and not attempted

- No redirects created, changed or deleted (4 pre-existing, untouched).
- No robots.txt, sitemap, canonical or `noindex` change anywhere.
- No theme published, duplicated, reset or rebased.
- No price, stock, SKU, variant, tax, payment, checkout or customer-data write.
- No new page, collection, article or product created.
- No order placed, no checkout completed, no marketing email triggered.
- No Google Indexing API call, no Merchant Center change, no ad activated.
- No external outreach, no paid app or subscription.


---

## R-007 — Detach site icon from 15 product galleries — **DEPLOYED + VERIFIED**

**Authorised by the owner on 2026-12-20.** Carried out with the safeguards they specified.

| Safeguard required | How it was met |
|---|---|
| Back up original media associations | `data/product_media_backup_2026-12-20.json`, captured before any write |
| Verify each product's identity and remaining photography | All 15 read from the Admin API first; `featuredMedia` confirmed a genuine photograph on every one |
| Never remove a product's only genuine image | Verified: no icon was `featuredMedia` anywhere; `jameson-ipa-edition` retains its single genuine photo |
| Remove associations, not the global asset | Used `fileUpdate { referencesToRemove }`. `productDeleteMedia` is deprecated and refused. Every file returned `fileStatus: READY` and remains in Files |
| Verify gallery and structured data after each batch | Pilot of 1 → verified → batch of 6 → batch of 9 → full re-verification of all 15 |

**Scope:** 16 associations across 15 products (`jameson-ipa-edition` had two icons).

**Verification, all passing:**
- Admin API: 0 icon media remain on any of the 15; `featuredMedia` unchanged on all 15
- Live `products.json`: icon-as-extra-gallery-image **15 → 0**; clean products **354 → 369**
- Live JSON-LD on all 15: `Product` + `Offer` + `Brand` intact, no icon in any schema block, price and `InStock` availability unchanged
- SKU and price re-checked against the pre-change snapshot: **0 mismatches across 15 products**
- No variant image cleared: all 15 have one variant with no variant-specific image

**Known remaining appearance, not a defect of this change:** the icon still appears in
related-product carousels and collection grids sitewide, because the **8 products with no
photograph at all** still use it as their only image. Confirmed on `/products/don-julio-blanco`
(a card for `espolon-tequila-reposado`) and `/products/patron-anejo` (a card for
`patron-silver`). This clears only when those 8 receive real photographs.

---

## R-008 — Two product title corrections (producer-verified)

**Deployed and independently verified. 2026-12-20.**

Two product titles stated facts the producers' own sites contradict. Both corrected via
`productUpdate`; both returned `userErrors: []`; both verified live.

| Product | Was | Now | Evidence |
|---|---|---|---|
| `starward-two-fold` | Starward Two-Fold **Double Grain** Whisky | Starward Two-Fold **Wheat & Single Malt** Whisky | starward.com.au/products/two-fold — titled "Two-Fold Wheat & Single Malt Whisky", 700mL/40%. Starward now applies "Double Grain Whisky" to **Honeycomb**, a different bottle, shown on that same page. |
| `espolon-tequila-reposado` | Espol**ó**n Tequila Reposado (acute) | Espol**ò**n Tequila Reposado (grave) | espolontequila.com brand module and image alt text both use the grave accent. |

SEO titles updated to match. `handle` unchanged on both, so **no URL changed and no
redirect was needed**.

**Post-change verification, both products, fetched live:**

| Check | starward-two-fold | espolon-tequila-reposado |
|---|---|---|
| HTTP | 200 | 200 |
| `<title>` | Starward Two-Fold Wheat & Single Malt Whisky 700ml \| SPIRITHAUS | Espolòn Tequila Reposado 700ml \| Los Altos \| SPIRITHAUS |
| H1 count | 1 | 1 |
| JSON-LD `name` | matches title | matches title |
| Price | AU$74.99 **unchanged** | AU$76.99 **unchanged** |
| Availability | InStock **unchanged** | InStock **unchanged** |
| Brand node | Starward Whisky, intact | Destiladora San Nicolás, intact |

Nothing else was touched: no price, stock, SKU, variant, description, tag, vendor,
collection or publication change.

**Deliberately not changed in the same pass — `patron-xo-cafe`.** A third claim, that its
750mL listing was a US format where Australian retail is 700mL, **did not survive
checking**: 700mL, 750mL and 1L are all genuinely sold in Australia. No change was made.
See `product_imagery.md`.

---

## R-009 — Alt text consistency fix following R-008

**Deployed and independently verified. 2026-12-20.**

R-008 corrected the `starward-two-fold` product title but left its media alt text reading
the old descriptor. Fixed.

| Field | Value |
|---|---|
| Media | `gid://shopify/MediaImage/38980794876150` |
| Was | `Starward Two-Fold Double Grain Whisky, 700mL` |
| Now | `Starward Two-Fold Wheat & Single Malt Whisky, 700mL` |
| Result | `userErrors: []` |
| Live verification | String found in rendered `/products/starward-two-fold` HTML |

Only the `alt` field changed. The image file, its product association, position and
`featuredMedia` status are untouched.

**Rollback:** `fileUpdate(files: [{ id: "gid://shopify/MediaImage/38980794876150", alt: "Starward Two-Fold Double Grain Whisky, 700mL" }])`

**No wider alt-text remediation was deployed, because the audit found no defect to
remediate.** See the alt-text addendum in `technical_audit.md` — in particular, that
`/products.json` reports null alt for every image and must not be used for this audit.

---

## R-010 — Product reclassification: RTD and flavoured liqueur out of Whisky

**Deployed and independently verified. 2026-12-20.**

**Mechanism matters here.** All 41 collections on this store are **rule-based**
(`CollectionConditionsSource`), not manual. There is no "add to collection" operation to
perform. Membership is driven entirely by tags:

- `/collections/whisky` = products tagged `whisky`
- `/collections/canned-cocktails` = products tagged `canned`
- `/collections/liqueurs-aperitifs` = products tagged `liqueurs`

So a reclassification is a **retag**. Only the `tags` field was written on each product.

| Product | Tags before | Tags after |
|---|---|---|
| `canadian-club-lemon-crush` | `ready-to-drink`, **`whisky`** | `ready-to-drink`, **`canned`** |
| `sheep-dog-peanut-butter-whiskey-700ml` | `flavoured`, `liqueurs`, `new`, `shots`, `spirits`, **`whisky`** | `flavoured`, `liqueurs`, `new`, `shots`, `spirits` |

Both returned `userErrors: []`.

**Sheep Dog needed less work than proposed.** Its `productType` was **already `Liqueur`**
and it was **already tagged `liqueurs`**, so it was already in Liqueurs & Aperitifs. The
only defect was the stray `whisky` tag putting it in the premium whisky collection as
well. Classification confirmed from its own description: *"bottled below full whiskey
strength and squarely in the flavoured spirits category."*

**Only one Canadian Club product existed, not three.** The "6-pack" and "Carton of 24"
seen on the collection page are **variants** of a single product, not separate products.

### Post-change verification

Rule-based collections recalculate asynchronously; membership was re-read after the
recalculation completed, then confirmed against live pages.

| Check | Result |
|---|---|
| `/collections/whisky` count | 60 → **58** in admin |
| `/collections/canned-cocktails` count | 13 → **14** |
| `/collections/liqueurs-aperitifs` count | **7, unchanged** (Sheep Dog was already a member) |
| Canadian Club memberships | `canned-cocktails`, `under-50` — **`whisky` gone** |
| Sheep Dog memberships | `spirits`, `liqueurs-aperitifs`, `new-this-month` — **`whisky` gone** |
| Live `/collections/whisky` | "Canadian Club", "Sheep Dog", "Peanut Butter", "Lemon Crush" — **all absent**; page reads **56 products** (58 less 2 DRAFT — consistent) |
| Live `/collections/canned-cocktails` | Canadian Club **present** |
| Live `/collections/liqueurs-aperitifs` | Sheep Dog **present** |
| Canadian Club PDP | HTTP 200, 1 H1, offers **$36.00 and $120.00 InStock**, JSON-LD Product+Offer+BreadcrumbList+LiquorStore+Organization intact |
| Sheep Dog PDP | HTTP 200, 1 H1, offer **$61.99 InStock**, same JSON-LD set intact |
| SKUs | `SH-RTD-CC-LEMON-CRUSH-6PK`, `SH-RTD-CC-LEMON-CRUSH-24PK`, `SH-LIQ-SHEEP-DOG-PEANUT-BUTTER-700` — **all unchanged** |
| Inventory | 10 / 3 / 0 — **unchanged** |
| Handles, prices, variant identities, status | **all unchanged**; 0 JSON-LD parse errors |

Preserved exactly as required: handles, prices, inventory, SKUs, variant identities.

### Sheep Dog ABV — nothing to correct

You asked for the ABV to be verified against the current stock label because Australian
variants may differ. **No ABV is published anywhere on this product** — not in the title,
not in the SEO title, not in the description, which says only "bottled below full whiskey
strength". There is therefore **no incorrect claim on the site to fix**, and that is the
safe state.

No ABV figure was added. Adding one without the label in hand would be inventing a
regulated product fact. If you want ABV published, read it off the bottle.

## R-011 — Espolòn media alt text

**Deployed and verified.** `gid://shopify/MediaImage/38980567630070`:
`Espolón Tequila Reposado, 700mL` → `Espolòn Tequila Reposado, 700mL`, matching the brand
spelling corrected in R-008. `userErrors: []`. Only the `alt` field changed.

**Rollback:** `fileUpdate(files: [{ id: "gid://shopify/MediaImage/38980567630070", alt: "Espolón Tequila Reposado, 700mL" }])`

---

## R-012 — Chivas Regal 12 duplicate resolved

**Deployed and independently verified. 2026-12-20.** One purchasable product, one approved
price, one authoritative URL.

**Identity — same physical product, confirmed.** Barcodes `080432402931` (UPC-A) and
`0080432402931` (EAN-13) are the **same GTIN**, zero-padded. Both 700 mL. Recorded cost per
item **$52.49 on both**. Neither record published an ABV, so there was no conflict to
resolve.

**Evidence for the survivor — `chivas-regal-12` retained:**

| | `chivas-regal-12` (kept) | long handle (retired) |
|---|---|---|
| Created / published | 2026-09-01 / **2026-09-01** | 2026-09-26 / 2026-11-27 |
| Price | **$59.99** (the preferred price) | $76.99 |
| Media | **4 images** incl. packaging box, 1366×1707 | 1 image |
| Description | Strathisla provenance, tasting notes, serves | shorter, generic |
| Vendor | **Chivas Brothers** (correct company) | "Chivas Regal" (brand, not company) |
| SKU | `SH-SCW-CHIVAS-REGAL-12-700` (matches Scotch collection) | `SH-WHY-CHIVAS-REGAL-12-700` |
| Orders | **none** | **none** |

Published nearly **3 months longer**, materially better content, correct vendor, and
already at the preferred price — so retaining it required **no price write at all**.

**Sales history:** verified that the store has 10 orders and the `sku:` filter works, then
confirmed **neither SKU has ever been ordered**. Nothing to preserve from sales, and no
evidence from sales favouring either record.

**Actions, in order:**
1. `urlRedirectCreate` `/products/chivas-regal-12-year-old-blended-scotch-whisky-700ml` →
   `/products/chivas-regal-12`. Created **before** retiring, so there was no 404 window.
2. Consolidated onto the survivor: added `gifting` tag (the retired record held that
   placement, and this product ships in a box) and the retired record's meta description
   (the survivor had none). **No photography copied** — the survivor already has 4 images
   at equal or better resolution; the retired record's single bottle shot added nothing.
3. Retired the duplicate: **`status: DRAFT`, not deleted.** Tagged
   `retired-duplicate-301-to-chivas-regal-12`; `duplicate-do-not-publish` removed as now
   redundant.
4. Normalised the survivor's barcode UPC-A → EAN-13. **This fixed a regression my own
   consolidation caused**: the theme emits `gtin13` only for 13-digit barcodes (verified —
   `patron-silver` at 12 digits emits none, `monkey-shoulder` at 13 emits), so retiring the
   13-digit record would have dropped `gtin13` from the site entirely for this product.

**Verification, all live:**

| Check | Result |
|---|---|
| Retired URL | **HTTP 301**, `location: /products/chivas-regal-12`, **1 hop**, final 200 |
| Survivor | HTTP 200, **1 H1**, self-canonical |
| Price | **one distinct offer: $59.99 AUD, InStock** |
| `gtin13` | `0080432402931` at product **and** offer level — restored |
| Brand | Chivas Brothers, intact |
| Sitemap | survivor present, **retired URL absent** |
| Internal links | `/collections/gifting`, `/collections/scotch-whisky`, `/collections/whisky` → survivor only, **0 to the retired URL** |
| Preserved | SKUs, barcodes, prices, inventory, order history, product IDs — all intact on both records |

**Price NOT changed.** The $59.99 preference was satisfied by retaining the record already
at that price. **Open for the owner:** at the recorded $52.49 cost, $59.99 is a **12.5%
gross margin** ($7.50); $76.99 would be 31.8% ($24.50). Whether 12.5% is acceptable is a
commercial decision and is not mine — see decision #18.

---

## R-013 — Incorrect `duplicate-do-not-publish` tag removed (owner decision #18b)

**Deployed and verified. 2026-12-20.** Two ACTIVE 1L products were carrying a tag that
marked them as duplicates. They are **not** duplicates: both are 1L bottles priced
proportionately against the store's own 700ml listings of the same line. The tag was
mislabelled and the store was ignoring it, so nothing was broken — this was housekeeping.

**Dependency check before writing** (the owner required proof that nothing relies on the tag):

| Dependency | Checked how | Result |
|---|---|---|
| Collection rules | Read the rule conditions of **all 41** collections | **No rule references the tag.** Every rule keys on a different tag, a vendor, or a price |
| Shopify Flow | Listed every app installed on the store | **Flow is not installed** — no workflow can exist |
| Publishing automation | `publications.autoPublish` on all three channels | **false** on Online Store, POS and Shop |
| Apps / integrations | Read each installed app's granted access scopes | `SpiritHaus product sync` holds **zero** access scopes, so it cannot read or write products at all. `Search & Discovery` holds `write_products`, and its live facet config uses eight metafield-driven groups, none of them this tag |
| Webhooks | `webhookSubscriptions` | Empty. **Caveat recorded:** this query only returns webhooks owned by the querying app, so it cannot prove another app has none. The access-scope evidence above is the stronger check |

**Writes — `tagsRemove` / `tagsAdd`, not `productUpdate`,** so only the named tag moved and
no other field was sent at all:

| Product | Before | After |
|---|---|---|
| `jim-beam-white-label-bourbon-1l` | `bourbon, duplicate-do-not-publish, mixers, spirits, whisky` | `bourbon, mixers, spirits, whisky` |
| `jack-daniels-old-no-7-tennessee-whiskey-1l` | `duplicate-do-not-publish, mixers, spirits, tennessee-whiskey, whisky` | `bourbon, mixers, spirits, tennessee-whiskey, whisky` |

**Second change, and why.** The owner's acceptance criterion was that both products remain
"correctly classified". The Jack Daniel's 1L was **not**: it was missing from
`/collections/bourbon` ("Bourbon & Tennessee") because that collection's rule matches the
tag `bourbon`, and the 1L was tagged `tennessee-whiskey` while **its own 700ml sibling and
Jack Daniel's Tennessee Honey are both tagged `bourbon`**. Adding `bourbon` follows the
store's own established convention for that collection and makes the two sizes consistent.
`productType` stays `Whiskey`, so no bourbon category claim is published in structured data,
and the page copy still states plainly that Old No. 7 is Tennessee whiskey rather than
bourbon. Collection went **14 → 15 products** and now holds both sizes.

**Verification, all live and after the writes:**

| Check | Jim Beam 1L | Jack Daniel's 1L |
|---|---|---|
| Admin status | ACTIVE | ACTIVE |
| Live page | 200, one H1 | 200, one H1 |
| Price | $86.99 unchanged | $108.99 unchanged |
| JSON-LD availability | `schema.org/InStock` | `schema.org/InStock` |
| `gtin13` | `5010278101311` | `0082184045367` |
| Add to cart | present | present |
| SKU / barcode / cost / variant / inventory | unchanged | unchanged |
| Published to Online Store, POS, Shop | yes | yes |
| Collections | whisky, spirits, bourbon | whisky, spirits, **bourbon (new)** |
| Tag present anywhere on the store | **no product carries it now** | — |

**Measurement note.** A first availability check appeared to find no `availability` in the
markup. That was my own grep pattern missing the space after the colon, not a site defect —
both pages carry `"availability": "https://schema.org/InStock"`.

---

## R-014 — Five dead product URLs that were still earning Google impressions, redirected

**Deployed and verified. 2026-12-20.** Found by reconciling the owner's Search Console export
against the 489-URL inventory: nine URLs in the export's Pages sheet matched nothing in the
live catalogue. Five of them are **renamed handles whose product still exists**, and all five
were returning **HTTP 404** while Google continued to show them — two inside the top 25.

| Dead URL (404) | 90-day impressions | Position | Redirected to |
|---|---|---|---|
| `/products/brown-brothers-moscato-750ml` | 34 | 51.3 | `/products/brown-brothers-moscato` |
| `/products/yellow-tail-bubbles-rose-750ml` | 15 | 20.9 | `/products/yellow-tail-bubbles-rose` |
| `/products/jim-beam-white-label-kentucky-straight-bourbon-1-ltr` | 9 | **13.2** | `/products/jim-beam-white-label-bourbon-1l` |
| `/products/pepperjack-barossa-shiraz-750ml` | 6 | 41.3 | `/products/pepperjack-barossa-shiraz` |
| `/products/brown-brothers-prosecco-750ml` | 6 | 48.8 | `/products/brown-brothers-prosecco-nv` |

Each target was confirmed **HTTP 200 and ACTIVE before** the redirect was created. Each mapping
is the same product under its current handle — no merchandising judgement, no content change,
no price, stock or catalogue write of any kind.

**Verified after deployment:** all five return **301 in a single hop** to the intended target,
final status **200**.

| Redirect | ID |
|---|---|
| moscato | `gid://shopify/UrlRedirect/625917395190` |
| yellow tail rosé | `gid://shopify/UrlRedirect/625917427958` |
| jim beam 1L | `gid://shopify/UrlRedirect/625917460726` |
| pepperjack | `gid://shopify/UrlRedirect/625917493494` |
| prosecco | `gid://shopify/UrlRedirect/625917526262` |

**Deliberately not redirected — owner decision needed (see `OWNER_DECISIONS.md` #23):**
`/products/the-dubliner-irish-whiskey-liqueur` (39 impressions, position 22.1) and
`/products/somersby-apple-sparkling-cider-10pk` (20 impressions, position 40.6). Both are
**DRAFT products**, so the 404 is correct behaviour rather than a fault, and whether they
should be republished or redirected is a stock decision, not a technical one. The Somersby URL
already 301s to `/collections/all` from a pre-existing rule.

**Not a defect, checked and cleared.** The export lists `https://spirithaus.com.au/` separately
(75 impressions, position 9.6) and `http://spirithaus.com.au/` (1 impression). Both 301
correctly toward `https://www.spirithaus.com.au/`. GSC reporting host variants separately on a
domain property is expected. The http non-www route does take **two hops**
(`http://spirithaus.com.au` → `https://spirithaus.com.au` → `https://www.spirithaus.com.au/`);
that is Shopify's own host handling and is not reachable from here.

---

## R-015 — Four 12-digit barcodes normalised to EAN-13, restoring `gtin13` emission

**Deployed and verified. 2026-12-20.** Same change the owner accepted in R-012, applied to the
rest of the catalogue. **Representation only — every GTIN is unchanged.**

**Why this one matters more than it looks.** The Search Console export shows **Merchant
listings converting at 25.71% from position 3.34, against 0.28% for product snippets at
position 51.57** — a 92× difference per impression — but on only 35 impressions in 90 days.
Free Merchant listings require a GTIN on the offer. The theme emits `gtin13` only for 13-digit
barcodes (established earlier in this project: `patron-silver` at 12 digits emitted none,
`monkey-shoulder` at 13 emitted). So a product with a perfectly good barcode stored in 12-digit
UPC-A form was silently ineligible.

**Complete scan: all 470 variants in the store were read.** Exactly four carried a 12-digit
barcode. All four are ACTIVE and all four are now padded:

| Product | Before | After | GSC 90-day |
|---|---|---|---|
| `patron-silver` | `721733000739` | `0721733000739` | **401 impressions, 5 clicks, pos 45.4** |
| `hibiki-japanese-harmony` | `080686934035` | `0080686934035` | 94 impressions, pos 58.9 |
| `patron-anejo` | `721733000715` | `0721733000715` | 59 impressions, pos 59.1 |
| `tanqueray-no-ten-gin` | `088110158606` | `0088110158606` | 7 impressions, pos 39.9 |

`patron-silver` is the **seventh-highest-impression page on the site**. It was ineligible for the
store's best-converting Google surface because of a missing leading zero.

**Verified live on all four:** `gtin13` now present in the JSON-LD, page 200, one H1, price and
`schema.org/InStock` unchanged. Hibiki's inventory quantity re-read at 11, unchanged.

**Not touched, flagged instead:** `st-agnes-vs-brandy-150ml` carries an **8-digit** barcode,
`93694117`. GTIN-8 is a legitimate GTIN, and padding an EAN-8 is not the same operation as
padding a UPC-A. Whether this is a real EAN-8 or an internal/truncated code cannot be
established from here, so nothing was changed. See `OWNER_DECISIONS.md` #25.

**This does not close the GTIN gap.** It fixes the four products that *had* a barcode in the
wrong form. The larger finding stands unchanged: **250 of 377 product pages emit no `gtin13`
because no barcode has been entered at all.** That needs supplier data, costs nothing, and is
now backed by measured evidence rather than inference.
