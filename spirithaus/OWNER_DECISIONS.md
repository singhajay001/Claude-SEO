# Owner decisions required

Ordered by severity. Each states the evidence, the options, and the exact change that would be applied.

> **Updated 2026-12-20, later the same day.** The owner supplied a replacement Returns & Refunds
> policy. It is **live at `/pages/returns`**. §1 and §3 below are therefore **RESOLVED**, and §2
> is **PARTLY RESOLVED** — one paste into Shopify admin is still required. See §1.

---

## 1. ~~P0 — contradictory refund policy~~ — **RESOLVED, one manual step outstanding**

**What the owner supplied.** A new Returns & Refunds policy, drafted around Australian Consumer
Law, which resolves every defect found:

| Defect | Resolved how |
|---|---|
| 30-day vs 14-day contradiction | Single window: **14 calendar days** from delivery |
| `[INSERT RETURN ADDRESS]` live | **No address published at all** — "contact us for the correct return address … before sending a product back". The correct fix, not a filled-in placeholder. |
| EU 14-day cooling-off on a NSW-only retailer | Removed |
| "unworn or unused, with tags" | Removed |
| Store-paid label vs customer-paid freight | Single statement: customer pays change-of-mind freight; SPIRITHAUS pays where ACL requires |
| 10/15 vs 5 business days | Single statement: **five business days** from approval |
| Raw Markdown rendering (§3) | Rendered as proper HTML — 9 sections, working links |

**Deployed.** `/pages/returns` — live and verified: 612 words, 1 × H1, 9 × H2, zero placeholders,
zero literal Markdown, zero contradictions.

**STILL OUTSTANDING — the owner must paste it once.** `/policies/refund-policy` is a Shopify
*policy* record, not a page. `shopPolicyUpdate` was attempted and **denied**:

> `Access denied for shopPolicyUpdate field. Required access: write_legal_policies access scope.`

Nothing was written to the policy, so **`/policies/refund-policy` still carries the old
contradictory text** and is the version linked from **checkout** and the footer policy strip.

**Do this:** open [Settings → Policies](https://admin.shopify.com/store/1312wd-hk/settings/legal),
switch the Refund policy editor to HTML view (`<>`), and paste
`patches/refund_policy_PASTE_INTO_ADMIN.html` — everything after the comment block. Until that
is done the two documents disagree, which is the original problem in a different place.

### Two deliberate departures from the old published policy — confirm these are intended

Both are lawful and the new text expressly preserves statutory rights, but both **reduce** what
was previously published, so they should not pass unnoticed:

1. **Change-of-mind remedy.** Previously a **refund**; now **exchange or store credit**.
2. **Damage notification window.** Previously **7 days**; now **preferably within 48 hours**.
   (Correctly framed as a recommendation that "does not limit your statutory consumer rights".)

### Two small additions made when rendering it

1. The text names the Delivery and Photo ID on Delivery policies, so those names were
   **hyperlinked** to `/pages/delivery` and `/pages/photo-id-on-delivery`.
2. `SPIRITHAUS PTY LTD` was extended to `SPIRITHAUS PTY LTD, NSW packaged liquor licence
   LIQP700301260.` — matching the previous version of this page and every other page on the
   site. **Say the word and it reverts to your text exactly.**

### Nothing was lost

The old page carried the **$9.95 redelivery fee** and the "refund the goods, retain the delivery
fee" term. The new policy defers these to the Delivery and Photo ID policies — and
`/pages/photo-id-on-delivery` already states both in full, verified. No published term disappeared.

---

## 2. **P0 — `/policies/terms-of-service` is publishing unfilled placeholders and an internal note**

> **Exact edits are now written out in [`patches/terms_of_service_EDIT_LIST.md`](patches/terms_of_service_EDIT_LIST.md).**
> Six items are resolvable from facts already on your own site; two need you (address, phone);
> one is for your adviser (governing law); one is **not** a defect and must be left alone.
> Re-verify afterwards with `python3 -I tools/verify_policies.py`.


**Not in the original brief. This is the more serious of the two policy defects.**

Verified live on 2026-12-20:

1. **An internal instruction to the merchant is visible to customers.** Section 9 renders, on the page:
   > `[NOTE TO MERCHANT: This section accurately characterizes Shopify's relationship with your store and should not be removed or modified.]`
2. **Section 25 "Contact information" is entirely unfilled** — `[INSERT TRADING NAME]`,
   `[INSERT BUSINESS ADDRESS]`, `[INSERT BUSINESS PHONE NUMBER]`,
   `[INSERT BUSINESS REGISTRATION NUMBER]`, `[INSERT VAT NUMBER]`.
3. **Four `[LINK]` placeholders** where the Privacy and Refund policies should be linked.
   Customers are told to review policies through links that were never inserted.
4. **Wrong jurisdiction.** Section 6 claims protection under *"U.S. and foreign patent,
   copyright and other intellectual property laws"*; Section 25 asks for a **VAT number**,
   which does not exist in Australia — this business has an **ABN** and charges **GST**;
   Section 22 sets governing law as wherever SPIRITHAUS *"is headquartered"*, unnamed.
5. **Nothing alcohol-specific** — no 18+ requirement, photo ID, licensed supply or NSW-only
   service area, all of which *are* properly covered in the authored `/pages/terms`.

Delete the `[NOTE TO MERCHANT: …]` bracket at the very least — that is an editorial leak, not
a term, and needs no legal thought. The rest is in `patches/terms_of_service.md`, including
which placeholders can be filled from already-published facts and which need a decision.

**The same access problem applies here.** `shopPolicyUpdate` is denied, so this cannot be fixed
from here either. It must be pasted in
[Settings → Policies](https://admin.shopify.com/store/1312wd-hk/settings/legal).
Guidance in `patches/terms_of_service.md`.

---

## 3. ~~P0 — refund policy pasted as raw Markdown~~ — **RESOLVED**

Fixed by the owner-supplied replacement, rendered as proper HTML. Live at `/pages/returns`:
verified zero literal `**` markers, zero literal `##` headings, and the previously broken
Photo ID link now works. **The same fix reaches `/policies/refund-policy` only once §1's paste
step is done.**

---

## 4. **P1 — 8 in-stock products have no product photograph**

Their only image is the 256×256 site icon, served to Google at `width=1200`. All 8 are
**active and in stock**. This fails Google's product-image requirements (so they are
ineligible for product rich results and Shopping), and it suppresses conversion on
the product page itself.

| Handle | Note |
|---|---|
| `patron-silver` | $85.99, flagship tequila — *Patrón Añejo beside it has a real photo* |
| `patron-xo-cafe` | |
| `amrut-fusion` | |
| `espolon-tequila-reposado` | |
| `monkey-shoulder` | |
| `rampur-double-cask` | |
| `starward-two-fold` | |
| `tequila-blu` | |

**Needed from owner:** genuine photography or brand-supplied assets the business is
licensed to use. A generated or substituted bottle image presented as a product photograph
is prohibited and was not produced.

---

## 5. **P1 — Theme connector permission (blocks the remaining technical work)**

`theme_bash` returns *"This connector requires additional permissions. The user needs to
reconnect it from connector settings with the appropriate access."*

Blocked by this, with findings already diagnosed and ready to apply:

- **Homepage mobile LCP 3.9 s** (performance 78 vs 92–96 elsewhere) — hero priority, ~90 ms render-blocking, ~59 KiB unused JS.
- **Colour contrast 1.01:1** — effectively invisible text (`#111110` on `#131312`) on the footer newsletter label and a button span. Needs 4.5:1.
- **Invalid heading order** on collection pages — product cards emit `<h3>` with no intervening `<h2>`.
- **Organization and LiquorStore JSON-LD are two disconnected entities** for the same business — no shared `@id`, so `sameAs` and the licence identifier never attach to the same node.
- **`/collections/all`** has no meta description and a 22-character title; it is a generated route, not a Collection record, so it is theme-only.

---

## 6. **P1 — `/collections/specials` is empty but live and indexable**

0 products, published to the online store, present in the sitemap. It is a rule-driven smart
collection built from live prices, so it will repopulate when something is reduced.
Unpublishing it removes a thin page from the index but risks it staying hidden later.
**Owner's call**; not actioned.

---

## 7. **P2 — Which Terms and which Privacy document governs?**

| Authored (linked in footer "Delivery and help") | Shopify default (linked in footer policy strip) |
|---|---|
| `/pages/terms` — "Terms of sale", 599 w, names ABN/ACN/licence | `/policies/terms-of-service` — 3,796 w generic |
| `/pages/privacy` — 782 w | `/policies/privacy-policy` — 2,374 w generic |

8-gram overlap is **0.000** and **0.001** — these are genuinely different documents, not
duplicates. Both sets are reachable from the footer. **Which governs a dispute?** A legal
question, not an SEO one. Checkout links to the `/policies/` versions.

---

## 8. **P2 — No phone number is published anywhere on the site**

Confirmed by regex sweep across all 486 live pages: email (`sales@spirithaus.com.au`), ABN
and licence appear; **no phone number does**. Two candidates exist but neither was published:
`0452480487` (Shopify shop record) and `(02) 9868 1070` (third-party directory listing for
the Marsfield premises). Neither was added to the contact page or to structured data.
**Confirm which, if either, is the customer line.**

---

## 9. **P2 — 250 of 377 products carry no GTIN or MPN**

Recommended by Google, not required. **Not invented.** Supplying real barcodes would improve
product rich-result and Shopping eligibility.

---

## 10. **P2 — 15 products carry the site icon as a junk gallery image**

`featuredMedia` is correct on all 15, so the primary image is fine. But a 256×256 icon sits
in the gallery carrying bottle-describing alt text (e.g. *"Talisker Skye Single Malt Whisky,
700mL"* on an icon). Deleting media across 15 records is a multi-record destructive write, so
it is **proposed, not applied**. Say the word and it is one batch.

---

## 11. **P1 — No search-data source is reachable; one costs money, one is free**

Four sources were tried on 2026-12-20. All four failed:

| Source | Result |
|---|---|
| Google Search Console | Service-account key missing from this session |
| Bing Webmaster Tools | No account configured |
| Ahrefs | Connected, but plan is `Free` with `units_limit_workspace: 0` |
| OpenRush | **HTTP 402 Insufficient credits** |

The consequence is concrete: **there is no organic baseline for this site.** No query, impression,
position or click figure exists in any artifact, and none was estimated. `keyword_map.csv` has
489 fully-populated rows of themes and intents derived from on-site evidence, but its
`monthly_search_volume`, `keyword_difficulty` and `current_position` columns all read
NOT AVAILABLE. `competitor_gap.md` is a feature and trust-signal gap, not a keyword gap.

Two routes out, and they are not equivalent:

1. **Restore the Search Console service-account key — free, and the higher value.** It gives real
   queries, impressions, positions and clicks *for this site*, which is the actual baseline the
   30/60/90 framework needs. Nothing else substitutes for it.
2. **Top up OpenRush — a spend, roughly 120–150 credits for a first pass.** It unlocks
   `compare_keyword_coverage` against the three verified peers, `inspect_search_visibility` and
   `compare_backlink_gap`. Useful, but it measures the market, not your own performance.

**No credits were purchased and no spend was made.** Per the brief, that needs approval.
If you only do one, do the free one.

### Also free: a PageSpeed Insights API key

Field Core Web Vitals (CrUX) are NOT AVAILABLE because the PageSpeed Insights API rate-limited
every request on the free anonymous tier (~100/day), on the first attempt and again on retry.
Setting a `PAGESPEED_API_KEY` raises this to 25,000/day and the key is free from the Google
Cloud console. Until then, only Lighthouse **lab** scores exist — real-user performance for this
site is unmeasured.

---

## 12. **P2 — 3 products have a genuine photograph, but at 256×256**

Separate from decision 4 and decision 10, and found by re-checking the classifier: those two
items concern the *site icon* standing in for a photo. These three have a real product
photograph that is simply far too small for a product page.

- `glenfiddich-12-year-old` — $79.99, in stock
- `chivas-regal-18` — $129.99, in stock
- `benriach-the-original-ten` — $99.99, in stock

**Nothing was generated or upscaled.** A substitute bottle image would breach the brief. These
need the real photograph at a usable resolution, from you or the supplier.

Worth recording how this surfaced: classifying images by *dimension* (256×256) reported
347/19/11, while classifying by the icon's actual *filename* reported 354/15/8. The filename
test is authoritative and matches the figures already published — the dimension test was
wrongly counting these three real photos as icons. The published counts did not change; this
third, smaller defect was found underneath them.

---

## 13. **P1 — No customer reviews exist, and the only honest fix costs money**

SPIRITHAUS publishes no rating or review on any of its 377 products. The Whisky List, a
verified peer, publishes named and dated customer reviews and actively solicits more.

**No reviews were invented and none ever will be.** Fabricated ratings would breach the brief,
Australian Consumer Law and Google's structured-data policy. `aggregateRating` markup must stay
absent until genuine reviews exist — emitting it without them is exactly the deceptive markup
the brief forbids.

The only legitimate route is collecting real post-purchase reviews, which needs an app, which
is **a spend requiring your approval**. Until then this gap stands, and it is recorded rather
than papered over.

---

## 14. Identify `tequila-blu` — blocks its product page entirely

**What I need: producer, NOM number, volume and expression.**

"Tequila Blu" does not resolve to a confirmed brand or producer. Of the eight products
with no photograph, this is the only one where the **product itself** could not be
identified — the other seven are known bottles awaiting a licensed image.

No image can be sourced for a bottle nobody can name. Sourcing a plausible blue-bottled
tequila photograph would be presenting a guess as a fact, which decision #2 explicitly
forbade. Nothing else on this page can move until this is answered.

## 15. `patron-xo-cafe` — discontinued; two questions

**Verified: Patrón XO Cafe is discontinued globally.** Australian retailers say so
plainly — Cellars Market ("DISCONTINUED / Last Stock!"), Kogan/My Liquor Online
("(Discontinued)"), Paul's Liquor ("considered a collectors item as this range has since
been discontinued").

**a) Should the page say so?** "Discontinued — final stock" is true, is a real reason to
buy now, and needs nothing invented. It is the only honest scarcity signal available
anywhere in this catalogue. I have not added it, because whether to merchandise a
discontinued line that way is a commercial call, not a copy fix.

**b) What volume is actually in stock?** The listing says 750mL. A claim that this was a
US-only format was **checked and refuted** — 700mL, 750mL and 1L are all genuinely sold in
Australia. So the listing may well be right. Only stock on hand can settle it, and I did
not change it on a guess.

Also note: Bacardi is unlikely to supply fresh photography for a discontinued line. The
rights request for this one should expect "no".

## 16. How to get photographs for the eight products

**Rights evidenced: 0 of 8.** Finding high-resolution images is trivial; being permitted
to publish them is the blocker, and no agent can clear it. Two routes:

- **Request rights from each brand owner.** Free, slow, seven requests (plus `tequila-blu`
  once identified). For Monkey Shoulder and Patrón Silver, ask explicitly which packaging
  is current for Australia — both are mid-livery-change and most images in circulation
  show the old bottle.
- **Photograph the stock yourself.** You hold the bottles. Owner-shot photography needs no
  permission, is unambiguously yours, and sidesteps both packaging traps because you would
  be photographing the bottle that actually ships. **For eight products this is very
  probably faster, and it is the route I would take.**

Costs no money either way. See `product_imagery.md`.

## 17. Move RTDs and flavoured liqueurs out of `/collections/whisky`

Verified on your own collection page: it currently lists **Canadian Club Lemon Crush 4.8%
375mL cans** (single, 6-pack and carton) and **Sheep Dog Peanut Butter Whiskey** alongside
Lagavulin and Yamazaki.

Moving these into their own collections would sharpen the premium positioning and the
topical focus of the whisky collection. **Costs nothing, needs no access, no theme work** —
it is purely a merchandising decision, which is why it is yours and not mine.

---

## 18. Duplicate product URLs — one has a live price conflict

Three ACTIVE products are tagged `duplicate-do-not-publish`. **The tag is being ignored —
all three are published and live right now.** They are not the same kind of problem.

**a) Chivas Regal 12 — a genuine duplicate, and this one needs attention today.**

| URL | SKU | Price |
|---|---|---|
| `/products/chivas-regal-12` | `SH-SCW-CHIVAS-REGAL-12-700` | **$59.99** |
| `/products/chivas-regal-12-year-old-blended-scotch-whisky-700ml` | `SH-WHY-CHIVAS-REGAL-12-700` | **$76.99** |

Same bottle, same 700 mL, both live, **$17.00 apart**. A customer can land on either page
and be quoted a different price for the same product. That is a trust problem before it is
an SEO problem, and the two URLs also compete for the same search query.

**I need you to tell me which price is correct and which URL to keep.** Then the other gets
a 301 redirect to it so the link equity and any existing rankings carry across. I have not
touched either, because unpublishing or merging products needs your approval and the
pricing question is yours to answer.

**b) The two 1L products are mislabelled, not duplicates.**

`jim-beam-white-label-bourbon-1l` (1 L, $86.99) against `jim-beam-white-label` (700 ml,
$52.99), and `jack-daniels-old-no-7-tennessee-whiskey-1l` (1 L, $108.99) against
`jack-daniels-old-no-7` (700 ml, $64.99). Different volumes at proportionate prices —
these look like legitimate separate products that someone tagged wrongly.

**Probably just remove the `duplicate-do-not-publish` tag from these two.** Confirm and I
will. Alternatively, if they genuinely should be down, say so — but they are live and
selling now, so leaving the contradiction unresolved is the worst of the three options.

## 19. Patrón XO Cafe — volume confirmed, "discontinued" needs a better source

**Volume: 750 mL is correct. Confirmed.** The Shopify barcode is `0721733000036`; the
Australian retailer listing carrying that same GTIN (`721733000036`) is the **750 mL**
one. SKU `SH-TEQ-PATRON-XO-CAFE-750` agrees. **No change needed** — and this vindicates
not changing it earlier on the unverified claim that 750 mL was a US-only format.

**On "discontinued":** you asked me not to claim it without current reliable evidence. I
agree with the caution, so to be precise about what I actually have — four Australian
retailers label it discontinued, including one whose barcode matches SPIRITHAUS's exactly.
That is consistent and current, but it is all **secondary** sourcing. I have **no
statement from Bacardi or an Australian distributor.**

So: good enough to record as a finding, **not good enough to publish on the product page.**
Nothing has been added to the site. If you want "discontinued — final stock" on the page,
confirm it with your supplier first; it is a strong and honest selling point, but only if
it is true.

Also worth noting: `productType` is **"Tequila"** on a coffee liqueur. Minor, and I have
not changed it because the tag `liqueurs` already classifies it correctly.

## 20. Tequila Blu — identity confirmed, expression still unconfirmed

**Your barcode lead checks out exactly.** Shopify variant barcode `9329982019802` matches
the Liquid Mix unit barcode you supplied, character for character. SKU `SH-TEQ-BLU-700`
confirms 700 mL. **Identity is now established** — this was previously the only one of the
eight where the product itself could not be named.

**But "Reposado, 38% ABV" is not confirmed, and may be wrong.** The product is titled
plainly "Tequila Blu" with no expression, and SPIRITHAUS's own description — *"Clean and
smooth, with cooked agave at the centre and a soft finish"* — describes an **unaged**
spirit. It mentions no oak, barrel or ageing anywhere. If it were a reposado, that
description would be unusual.

**Read it off the rear label.** That settles expression and ABV at once, and it is the same
shot the photography register already calls for. I have published neither "Reposado" nor
"38%", because both would be guesses about a regulated product fact.

What SPIRITHAUS's own copy does establish: 100% blue agave (not a mixto), ASM Liquor,
distilled in Mexico, master distiller Agustín Sánchez.

---

## 21. Chivas Regal 12 — the landed cost and its GST basis

**Status: open. R-013 touched no price and no price will be written without a yes here.**

The owner set the condition: confirm the $52.49 recorded landed cost and its GST treatment
before changing the selling price, and compute margin on a GST-exclusive basis against a 32%
reference target.

**What Shopify can and cannot tell us.** The store is `taxesIncluded: true`, so the $59.99 on
the page includes GST. The `Cost per item` field — $52.49 on both Chivas records — has **no
tax flag at all**, so Shopify cannot say which basis it is on. That is the question only the
owner's purchase records can settle.

**Margin is a ratio, so the GST cancels when both sides share a basis.** Dividing price and
cost by 1.1 gives the same percentage as dividing neither. The two possible answers are:

| If $52.49 is… | Margin at $59.99 | Price needed for 32% |
|---|---|---|
| on the same (GST-inclusive) basis as the price | **12.50%** — $7.50 a bottle | **$77.19** |
| GST-exclusive, while the price includes GST | **3.75%** | $84.91 |

**Catalogue evidence points to the first row.** Across 300 variants, cost sits at almost
exactly 0.68 × the GST-inclusive price on a large cluster: `penfolds-grange` 31.85%,
`krug-vintage` 31.83%, `dow-s-30-year-old-tawny-port` 31.99%, and — directly relevant — the
two 1L products in R-013 at 32.16% and 31.97%, and the **retired** Chivas record at 31.82%.
A 32% target lands exactly only when cost and price share one basis. This is arithmetic
inference, **not** a confirmed accounting fact.

**What this implies, if the inference holds.** $76.99 was the house formula applied correctly;
$59.99 was not. The record kept on evidence is the one priced below the house target, which
is why this needs a decision rather than an automatic correction — the owner expressly said
not to apply 32% to every product.

**Three questions:**

1. Is $52.49 the current landed cost, and is it GST-inclusive or GST-exclusive?
2. Is 12.5% acceptable on this line (a volume blend, and the single cheapest route into
   Chivas on the site), or should it move toward the $77.19 house price?
3. If it moves, does the published price change, or does the cost need renegotiating first?

Nothing here is urgent in the SEO sense — one product, one price and one URL are already
correct and verified. This is purely commercial.

---

## 22. Products priced at or below recorded cost

**Status: open. Reported only — no price was touched.**

Found while answering decision #21, on the same ratio basis. Two products are **priced below
their recorded cost**:

| Product | Price | Recorded cost | Margin |
|---|---|---|---|
| `four-pillars-navy-strength-gin` | $99.99 | $103.37 | **−3.38%** |
| `ink-gin` | $69.00 | $69.13 | **−0.19%** |

And eleven more below 15%: `glenfiddich-18-year-old` 5.48%, `nikka-from-the-barrel` 7.04%,
`monkey-shoulder` 7.90%, `yamazaki-12-year-old` 8.14%, `patron-silver` 10.50%,
`hakushu-12-year-old` 11.40%, `jose-cuervo-especial-reposado` 11.51%, `chivas-regal-12`
12.50%, `brown-brothers-prosecco-nv` 12.81%, `chivas-regal-18` 14.63%,
`glenfiddich-12-year-old` 14.98%.

**Read from 300 of roughly 437 variants, so this list is not exhaustive.** It is what
surfaced while checking the Chivas question, not a completed pricing audit. Some of these
may be deliberate — loss leaders, cost figures that are stale, or allocation lines held at
a keen price. Two sit below cost, which is worth a look whatever the reason.

A full margin pass across every variant is a contained piece of work if wanted. It needs no
new access and spends nothing.

---

## 23. Two DRAFT products are still earning Google impressions

**Status: open. Nothing changed — this is a stock decision, not a technical one.**

Found by reconciling the Search Console export against the live catalogue.

| URL | 90-day impressions | Position | State |
|---|---|---|---|
| `/products/the-dubliner-irish-whiskey-liqueur` | 39 | 22.1 | DRAFT, returns **404** |
| `/products/somersby-apple-sparkling-cider-10pk` | 20 | 40.6 | DRAFT, already 301s to `/collections/all` |

The five *renamed* dead URLs found in the same reconciliation were redirected without asking
(R-014) because the same product still exists under a new handle — that is a pure technical
repair. These two are different: the products are deliberately unpublished, so the 404 is
correct behaviour, and redirecting them would be a merchandising choice.

**The question:** are these coming back into stock? If yes, republish and the impressions become
useful. If no, say so and they get a 301 to the nearest live equivalent — Irish whiskey liqueur
to `/collections/liqueurs-aperitifs`, cider to the nearest sensible collection, noting there is
no cider collection at present. Leaving them as 404s is also a valid answer; Google will drop
them in time.

---

## 24. Non-alcoholic: the largest measured demand gap on the site

**Status: open. Needs a buying decision before any SEO work is worth doing.**

`/collections/low-no` is the **single highest-impression page on the whole site** — 1,000
impressions in 90 days — and it returned **zero clicks** at average position 57.5. The query
cluster behind it is consistent and sizeable in this dataset:

| Query | Impressions | Position |
|---|---|---|
| `non alcoholic spirits` | 164 | 59.2 |
| `non alcoholic drinks` | 104 | 57.2 |
| `non alcoholic` | 71 | 61.5 |
| `alcohol free drinks` | 55 | 58.9 |

The collection holds **four products**, all from one supplier (three Naked Life cans and one
Tommy's margarita mix). The page itself is not the problem — title, meta description, H1 and
six H2 sections are all specific and correct. It ranks at 57 because there is very little behind
it, against competitors carrying dozens of non-alcoholic spirits.

**This is a range decision, not a copy decision.** No amount of on-page work moves a four-product
collection into the top 20 for `non alcoholic spirits`. If the category is wanted, it needs
stock — non-alcoholic gin and aperitif substitutes are the obvious entry points. If it is not
wanted, the honest move is to stop expecting that page to rank and leave it as a service page for
customers already on the site.

**No claim is made here about search volume.** These are Search Console impressions for this
property, not market volume, and the two are not interchangeable.

---

## 25. `st-agnes-vs-brandy-150ml` carries an 8-digit barcode

**Status: open. Deliberately not changed.**

The barcode on file is `93694117` — eight digits. GTIN-8 is a legitimate GTIN, so this may be
entirely correct, in which case the standard 13-digit representation is `0000093694117`. But it
could equally be an internal or truncated code, and padding the wrong thing would publish a
GTIN that identifies nothing.

The four genuine 12-digit UPC-A barcodes were padded in R-015 because UPC-A to EAN-13 is an
unambiguous, lossless, standard conversion. This one is not unambiguous, so it was left alone.

**The question:** does the physical bottle carry an 8-digit EAN-8? One look at the label settles
it. If yes, it can be padded the same way and the product becomes Merchant-listing eligible.
