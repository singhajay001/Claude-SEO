# STATUS — SPIRITHAUS Project ORGANIC 48

**Last updated:** 2026-12-20, after building the three outstanding brief artifacts
(`keyword_map.csv`, `competitor_gap.md`, `data/product_change_manifest.csv`).

## Where this stands

Discovery, audit, baseline and evidence pack are **complete**. **Two changes are live.** Two of
the three P0s are **resolved**. The remaining work is blocked on **two connector permissions** —
`write_legal_policies` for the policy records, and theme file access for everything else.

## Honest note on the 48-hour frame

This work does not run as a continuous 48-hour process. It runs in sessions, and a session ends
when the turn ends. The brief's clock is therefore treated as a **work plan, not elapsed wall
time**, and no checkpoint below claims time that did not pass. What follows is what was actually
completed, not a schedule that was performed.

Nothing here was produced by parallel specialist agents. The agent letters (A, C, D, E, F, G, H)
in `data/page_plan.csv` are **ownership labels for the work streams**, assigned so the plan maps
onto the brief's model. The analysis was done with deterministic scripts whose inputs and
outputs are saved in `data/`, which is more reproducible than a fan-out would have been and is
stated plainly rather than dressed up.

## Completed

| Stream | Status |
|---|---|
| Access verification | **DONE** — target store confirmed as SPIRITHAUS; theme access and GSC confirmed unavailable |
| Pre-change snapshot | **DONE** — 489-URL crawl + policy bodies + per-URL inventory |
| Full crawl | **DONE** — 486 × 200, 3 × 404, 0 broken links |
| Catalog reconciliation | **DONE** — 437 = 377 active + 60 draft, four sources agree |
| Technical SEO audit | **DONE** — `technical_audit.md` |
| Structured data audit | **DONE** — offer accuracy verified against live data, 0 mismatches |
| Collections audit (41) | **DONE** — all have specific, accurate SEO title + meta; no change needed |
| Article audit (32) | **DONE** — 774–2,071 words, 0 missing alt, 0 thin; no change needed |
| Delivery + region pages (29) | **DONE** — duplication measured; `/pages/delivery` verified accurate |
| Policy audit | **DONE** — 3 P0s found, patches written |
| Performance baseline | **DONE, with caveats** — Lighthouse 5 templates; no field data available |
| Contact page fix | **DEPLOYED + VERIFIED LIVE** |
| Returns & refunds policy (owner-supplied) | **DEPLOYED + VERIFIED LIVE** at `/pages/returns` |
| Product change manifest (377 rows) | **DONE** — `data/product_change_manifest.csv`; zero product fields written |
| Keyword map (489 rows) | **DONE, demand columns NOT AVAILABLE** — `data/keyword_map.csv` |
| Competitor gap | **DONE as a feature/trust gap** — `competitor_gap.md`; 3 peers verified by page fetch |
| Same policy on `/policies/refund-policy` | **BLOCKED** — `shopPolicyUpdate` denied; owner must paste |

## Next actions, in order

1. **Owner, 2 minutes:** paste `patches/refund_policy_PASTE_INTO_ADMIN.html` into
   [Settings → Policies](https://admin.shopify.com/store/1312wd-hk/settings/legal), HTML view.
   Until then `/policies/refund-policy` — the copy linked from **checkout** — still carries the
   old contradictory text, so the two documents disagree.
2. **Owner:** `OWNER_DECISIONS.md` §2 — the Terms of Service placeholders. The leaked
   `[NOTE TO MERCHANT: …]` needs no legal thought; delete it.
3. **Owner:** confirm the two deliberate reductions in the new policy (change-of-mind remedy is
   now exchange or store credit rather than a refund; damage notification is now 48 hours rather
   than 7 days). Both lawful, both noted in §1.
4. **Owner:** reconnect the Shopify connector with theme permissions. This single step unblocks
   B-001 to B-005, which is the whole remaining technical backlog.
5. **Owner:** restore the Google Search Console service-account key. Until then there is no
   organic baseline and no way to prioritise by demand rather than by structure.
6. **Owner:** supply photographs for the 8 products listed in §4, or confirm they should be
   drafted until assets exist.
7. **Then:** apply R-003 to R-005 and B-001 to B-005, re-crawl, re-run Lighthouse from an
   unrestricted network, and re-measure.

## Resume instructions

Everything needed to resume is in this directory. Re-run the crawl with:

```bash
python3 -I tools/crawl.py <(cut -d, -f1 data/url_inventory.csv | tail -n +2) fresh_crawl.csv
```

Then diff `fresh_crawl.csv` against `data/raw_crawl_2026-12-20.csv` to see what moved.

Last successful operation: `pageUpdate` on `gid://shopify/Page/133808652534` (`/pages/returns`),
verified live. The one failed operation, `shopPolicyUpdate`, was **denied before execution** —
nothing was written and no state is ambiguous. No write is pending or partially applied.

## Verification you can run yourself

```bash
python3 -I tools/verify_policies.py
```

Read-only; fetches the three legal documents and asserts. As of 2026-12-20 it reports
**7 PASS, 12 FAIL** — every pass is `/pages/returns`, which was deployed; every failure is in
the two records that need the `write_legal_policies` scope and must be pasted by hand.
It will read all-pass once both admin pastes are done.

## The two manual steps, in order

1. **Refund policy** — paste `patches/refund_policy_PASTE_INTO_ADMIN.html` into
   [Settings → Policies](https://admin.shopify.com/store/1312wd-hk/settings/legal), HTML view.
   Do this **first**: the Terms of Service edit list links to this record.
2. **Terms of service** — apply `patches/terms_of_service_EDIT_LIST.md` in the same place.
   Start with edit A1, which deletes the `[NOTE TO MERCHANT: …]` sentence currently being
   served to customers.

---

# Status by category (owner decision #6)

Decision #6 asked for a clear distinction between five states. Here it is, complete.

## 1. Deployed and independently verified

Every one re-fetched from the live site after the change.

| Ref | Change | Verification |
|---|---|---|
| R-005 | `/pages/contact` body written (was empty) | Live: 317 words, 1 H1, 5 H2, 5 internal links. No phone invented. |
| R-006 | `/pages/returns` replaced with owner-supplied policy | Live: all 11 assertions pass |
| R-006b | `/pages/returns` + "Orders placed before this policy" | Live: clause present; `updatedAt` 2026-12-20T07:34:56Z |
| R-007 | Site icon detached from 16 product-media slots across 15 products | Icon-as-extra 15 → 0; clean 354 → 369; 0 icons in any JSON-LD; featuredMedia unchanged on all 15; 0 price/SKU drift |
| R-008 | 2 product titles corrected (producer-verified) | Both live, 1 H1 each, JSON-LD matches, AU$74.99 / AU$76.99 and InStock all unchanged |
| R-009 | `starward-two-fold` media alt text realigned to the corrected title | String found in live rendered HTML. Alt-text audit across the catalogue found **no defect** — see technical_audit.md |
| R-010 | RTD + flavoured liqueur reclassified out of Whisky (retag; all collections are rule-based) | Whisky 60→58, Canned Cocktails 13→14, Liqueurs 7 unchanged. Live pages confirm. Prices, SKUs, inventory, variants, handles all unchanged |
| R-011 | `espolon-tequila-reposado` media alt realigned to the corrected brand spelling | `userErrors: []`, alt field only |
| R-012 | Chivas Regal 12 duplicate resolved: one product, one price, one URL | 301 single hop to `/products/chivas-regal-12`; survivor 200, 1 H1, self-canonical, **one offer $59.99 InStock**, `gtin13` restored; duplicate DRAFT not deleted; retired URL out of sitemap; all internal links repointed. **No price written** |
| R-013 | Incorrect `duplicate-do-not-publish` tag removed from the two 1L products (owner decision #18b); Jack Daniel's 1L also added to Bourbon & Tennessee for consistency with its own 700ml sibling | Dependency check first: no collection rule (41/41 read), Flow not installed, `autoPublish` false on all 3 channels, sync app holds zero scopes. Both ACTIVE and purchasable after the write; prices, SKUs, barcodes, cost, variants, inventory and publication status unchanged. Bourbon collection 14→15 |
| R-014 | Five dead product URLs that were still earning Google impressions, 301'd to the same product's current handle | All five verified 301 in **one hop**, final 200. Targets confirmed ACTIVE and 200 beforehand. No product record, price, stock or content touched |
| R-015 | Four 12-digit UPC-A barcodes padded to EAN-13, restoring `gtin13` and Merchant-listing eligibility | Complete scan of **all 470 variants**; exactly four affected. All four now emit `gtin13` live; price, SKU, variant and inventory unchanged. Representation only — **GTIN identical** |

## 2. Implemented but awaiting verification

**None.** Every deployed change in this project has been verified against the live site.
Nothing is sitting in this state.

## 3. Ready for manual deployment

Blocked only because `shopPolicyUpdate` needs the `write_legal_policies` scope this
connector lacks. The mutation was attempted once, refused, and **nothing was written** —
there is no half-applied state.

| File | Target | Why it matters |
|---|---|---|
| `patches/refund_policy_PASTE_INTO_ADMIN.html` | Settings → Policies → Refund policy | This is the copy **linked from checkout**. Still serves a 30-day window contradicting your 14-day policy, an `[INSERT RETURN ADDRESS]` placeholder, raw `**`/`##` markdown, and an EU cooling-off clause. |
| `patches/terms_of_service_PASTE_INTO_ADMIN.html` | Settings → Policies → Terms of service | Still serves 5 `[INSERT` placeholders, 4 literal `[LINK]` tokens, a leaked `NOTE TO MERCHANT` note, a VAT reference and US-only IP wording. |

Paste the refund policy **first** — the ToS links to it. Then run
`python3 -I tools/verify_policies.py`.

**The policy workstream is NOT complete.** Decision #1 said not to call it complete until
the checkout-linked policies and customer-facing pages are verified consistent. They are
not: `/pages/returns` is correct and verified; the two `/policies/` records are still
wrong. `verify_policies.py` currently reports **7 PASS / 12 FAIL** — every pass on
`/pages/returns`, every failure in the two admin-only records. It will report 19 PASS once
both pastes are done. That is the gate, and it is not mine to close.

## 4. Blocked by permissions

| Item | Blocker |
|---|---|
| Footer newsletter contrast failure — **1.01:1**, `#111110` on `#131312` | Theme connector: "requires additional permissions" |
| Collection card heading order — `h3.sh-card__name` with no intervening `<h2>` | Same |
| Homepage LCP 3.9s / mobile performance 78 | Same |
| `producer` facet label renders lowercase where all 7 others are title case | Same |
| `Organization` JSON-LD has no `@id`, so it never resolves to the `LiquorStore` node | Same |
| `ItemList` on the 41 collection pages | Same |
| Distillery/brand landing pages | Same + writing time |
| Postcode-to-zone delivery table | Same |

All eight are specified and ready to implement the moment theme access is granted. None
needs a decision first except the phone number (decision #10).

## 5. Outstanding — owner input required

25 decisions in `OWNER_DECISIONS.md`. The ones that actually block work:

- **#14 `tequila-blu` identity** — blocks that product page entirely
- **#16 photograph route** for the 8 products — rights evidenced **0 of 8**; self-shooting
  is free and probably faster
- **#15 `patron-xo-cafe`** — discontinued; whether to say so, and actual volume in stock
- **#10 phone number** — both named premium competitors publish one
- **#13 reviews platform** — costs money; the single largest competitive gap; **not
  authorised, not purchased**
- **GTIN/MPN on 250/377 offers** — needs supplier barcode data; free; best
  value-per-dollar item on the list
- **OpenRush credits** — expenditure; **not authorised and not purchased**

## Measurement still NOT AVAILABLE — unchanged

Google Search Console, Bing, Ahrefs (free tier, 0 workspace units), OpenRush (HTTP 402,
credits exhausted — not topped up, expenditure unauthorised), PageSpeed/CrUX field data
(HTTP 429 on retry). **No ranking, volume, difficulty, traffic or conversion figure
appears anywhere in this pack**, for SPIRITHAUS or for any competitor. Keyword and
competitor work was completed on public structural evidence only, as decision #3 directed.

Organic ranking, indexation and revenue movement are **not** gates here and have not been
claimed. The 48-hour frame is a work plan, not elapsed time.


## R-012 and R-013 — the owner's follow-up checks, answered

**Barcode representation changed; the GTIN did not.** Recorded explicitly, as the owner
asked. R-012 rewrote the surviving variant's barcode from `080432402931` (UPC-A, 12 digits)
to `0080432402931` (EAN-13, 13 digits). These are the **same GTIN**: EAN-13 is UPC-A with a
leading zero, and the check digit is unchanged. Nothing about the physical product, the
supplier's barcode or the scanned value changed. The rewrite exists only because the theme
emits `gtin13` for 13-digit barcodes and nothing for 12-digit ones, and retiring the record
that happened to hold the 13-digit form would otherwise have dropped `gtin13` from this
product's markup. The 12-digit form is preserved in `rollback.md`.

**No inventory was stranded and nothing is double-counted.** Verified directly rather than
assumed. Both records point at **separate inventory items**
(`52884467122422` survivor, `53064788082934` retired). Both have `tracked: false`, and at
the single location `SPIRITHAUS Dispatch` both read **on_hand 0, available 0, committed 0**.
So there was never any tracked stock on either record: moving one to DRAFT could not strand
sellable units, and because the two inventory items are distinct and both sit at zero,
no quantity is counted twice. Untracked variants sell regardless of quantity, which is why
the survivor still reports `availableForSale: true` at quantity 0 — the same measurement
artefact already recorded in `qa_results.md` (#4).

**Gross margin, computed as the owner directed.** Margin is a ratio, so when cost and price
sit on the same GST basis the GST cancels out and the figure is identical whether you divide
both by 1.1 or neither. The store is configured `taxesIncluded: true`, so displayed prices
include GST. Which basis the stored cost uses is **not recorded anywhere in Shopify** — the
`Cost per item` field carries no tax flag. The catalogue answers it by inference: across
300 variants read, cost sits at almost exactly **0.68 × the GST-inclusive price** on a large
cluster of items — `penfolds-grange` 31.85%, `krug-vintage` 31.83%, `dow-s-30-year-old-tawny-port`
31.99%, `jim-beam-white-label-bourbon-1l` 32.16%, `jack-daniels-old-no-7-tennessee-whiskey-1l`
31.97%. A 32% house target falls out exactly only if cost and price share one basis, which is
strong evidence that they do. **This is inference from catalogue arithmetic, not a confirmed
accounting fact**, and the owner's own condition — confirm the $52.49 landed cost and its GST
treatment — still stands.

On that basis:

| | Margin | Notes |
|---|---|---|
| `chivas-regal-12` at **$59.99** (live now) | **12.50%** | $7.50 a bottle |
| The retired record at $76.99 | 31.82% | essentially the 32% house target |
| Price that would give 32% at a $52.49 cost | **$77.19** | if cost is on the same basis as price |
| Same, if $52.49 turns out to be GST-exclusive | $84.91 | and $59.99 would then be only 3.75% |

**No price was written, and none will be** until the owner confirms. Retaining
`chivas-regal-12` required no price write, because it was already at $59.99.

**Low-margin items found while checking** — reported, not acted on, because the owner
directed that the 32% target not be applied automatically to every product. Two are
**priced below recorded cost**: `four-pillars-navy-strength-gin` $99.99 against $103.37
(**−3.38%**) and `ink-gin` $69.00 against $69.13 (**−0.19%**). Below 15%:
`glenfiddich-18-year-old` 5.48%, `nikka-from-the-barrel` 7.04%, `monkey-shoulder` 7.90%,
`yamazaki-12-year-old` 8.14%, `patron-silver` 10.50%, `hakushu-12-year-old` 11.40%,
`jose-cuervo-especial-reposado` 11.51%, `chivas-regal-12` 12.50%,
`brown-brothers-prosecco-nv` 12.81%, `chivas-regal-18` 14.63%,
`glenfiddich-12-year-old` 14.98%. These are read from 300 of roughly 437 variants, so the
list is **not exhaustive** — it is what surfaced while answering the Chivas question.

## Blockers re-tested 2026-12-20, both still in place

| Blocker | How tested | Result |
|---|---|---|
| Shopify legal policies | Read the connector's granted access scopes directly | Holds `read_legal_policies`, **not** `write_legal_policies`. No mutation attempted this round — the scope list is conclusive, so there was no reason to fire a write that would be refused |
| Theme files | `theme_bash` against the **unpublished** `spirithaus-theme/staging` theme, read-only `ls` | Refused: *"This connector requires additional permissions. The user needs to reconnect it from connector settings."* No theme file has been read or written at any point in this project |

Restoration steps for both are in `permissions_restore.md`. Until the first is restored the
two policy records cannot be deployed from here by any route — a URL redirect cannot stand in,
because `/policies/refund-policy` resolves to a real record and Shopify redirects do not fire
on paths that resolve. The paste-ready files remain the only path, and the acceptance test
stays `tools/verify_policies.py` reporting **19 PASS**.

## Findings noted while working, deliberately not acted on

Surgical scope: these surfaced incidentally and are not part of any instruction given, so
they are recorded rather than changed.

- `jim-beam-white-label-zero-sugar-cola` — a 375mL premixed RTD (`productType: Ready to
  Drink`) sitting in `/collections/bourbon` and in **no** RTD collection, because it is
  tagged `ready-to-drink` but not `canned`. Same defect class as R-010, but in a collection
  the owner's decision #17 did not name. One-line fix if wanted: add `canned`, remove
  `bourbon`.
- `pure-blonde-low-carb-lager-24-pack` — ACTIVE, published, and in **zero** collections.
  There is no beer collection among the 41, so it is reachable only by search and sitemap.


## Search Console data arrived — measurement is no longer NOT AVAILABLE

The owner supplied a *Performance on Search* export on 2026-12-20: **web search, 2026-09-24 to
2026-12-18**. Parsed sheets are committed under `data/gsc/`; the numbers are folded into
`baseline_metrics.md`, and `keyword_map.csv` gained four measured columns
(`gsc_clicks_90d`, `gsc_impressions_90d`, `gsc_ctr_90d`, `gsc_avg_position_90d`) with
`current_position` populated for the **251 of 489 inventoried URLs** that appear in the export.

**What it does and does not supersede.** Clicks, impressions, CTR and average position are now
measured, not inferred. **Search volume and keyword difficulty remain NOT AVAILABLE** — GSC
reports impressions, which are not volume, and nothing here converts one into the other. The
Queries sheet is capped at 1,000 rows covering 23 of 81 clicks, so **72% of clicks sit in
queries Google does not disclose**; no statement about "which queries drive clicks" can be
complete. Ahrefs, OpenRush and CrUX are all still unavailable, and the GSC *API* is still
unavailable too — this was a manual export, so index coverage, URL inspection and sitemap
status are not in it.

Totals: **81 clicks, 15,573 impressions, 0.52% CTR, average position ~37**, 86.8% of it
Australian.

### Ranked opportunities the data actually supports

1. **The GTIN gap is now evidenced, not argued.** Merchant listings: **25.71% CTR at position
   3.34**. Product snippets: **0.28% at position 51.57**. A 92× gap per impression — but
   Merchant listings got only 35 impressions in 90 days, because free Merchant listings need a
   GTIN and **250 of 377 product pages emit none**. R-015 fixed the four products whose barcode
   was merely in the wrong format. The remaining ~246 need barcodes entered. **Costs nothing,
   needs no access, and is now the best-evidenced item in the pack.**
2. **Desktop ranks 21 positions worse than mobile.** Mobile averages **26.79**, desktop
   **47.45** — on 37% *more* desktop impressions. Mobile takes 72% of clicks. Worth
   understanding before any further performance work, and it cuts against the assumption that
   mobile is where the problem is.
3. **Non-alcoholic is the biggest single demand gap** — `/collections/low-no` is the
   highest-impression page on the site (1,000) with **zero clicks** at position 57.5, behind a
   four-product range. Range decision, not a copy decision. See decision #24.
4. **Delivery intent is real but must stay honest.** `alcohol delivery sydney` 161 impressions
   at 41.6, `same day alcohol delivery sydney` 151 at 36.3, `spirit delivery near me` 84 at
   28.2, `spirit delivery near annandale` 66 at 22.3. `/pages/delivery` draws 882 impressions
   for 3 clicks at position 30.1. **The store offers same-day *dispatch*, not same-day
   delivery**, so the second of those queries cannot be answered with a matching claim — the
   page already says "order before 2pm for same day dispatch" and that wording must stay.
5. **Brand: the store does not rank first for its own name.** `spirithaus` sits at **position
   8.6** (37 impressions, 6 clicks, 16.2% CTR). Worth knowing why before spending anywhere else.
6. **Striking distance, honestly scoped.** Only six queries sit at position 8–20 with 20+
   impressions. Three of them are the **Yellow Tail Sophie Monk prosecco rosé** cluster (83
   impressions combined, positions 12.6–15.5) — and **the store does not stock that product**;
   it ranks with a different Yellow Tail bottle. That is a stocking question, not an
   optimisation one, and no page should imply the product is available. The other two are
   `cheap wine` (43 impressions, 10.9) and `chandon price` (35 impressions, 10.8).

### Checked and cleared — not defects

- `/pages/photo-id-on-delivery` ranks **7.6** on 562 impressions for 1 click. Title, meta
  description and H1 are all specific and correct; it is an informational page meeting
  informational queries. No defect found, nothing changed.
- `https://spirithaus.com.au/` appears separately (75 impressions, position 9.6) and 301s
  correctly. GSC splitting host variants on a domain property is expected. The `http://` non-www
  route takes two hops, which is Shopify's own host handling and not reachable from here.


## The barcode gap, measured and turned into a worksheet

`data/barcode_gap_by_supplier.csv` — **255 rows, one per offer that needs a barcode**, covering
**225 products across 138 brands**, sorted so the brands with the most Search Console
impressions come first. Built 2026-12-20 by fetching all 376 live product pages and reading
what Google actually sees, not what the admin says.

### The numbers, reconciled

| Measure | Value |
|---|---|
| Live ACTIVE product pages fetched | **376 of 376, all HTTP 200** |
| Offer nodes in the markup | 408 |
| Offers emitting `gtin13` | 158 |
| **Offers emitting no `gtin13`** | **250 of 408** |
| **Pages emitting no `gtin13` at all** | **221 of 376** |
| Pages where some variants have one and some do not | 4 |
| Rows in the worksheet | **255** = the 250 missing offers + 5 rows on the 4 partial pages |

**A correction to this pack.** `technical_audit.md` reported "250 of 377" offers missing a GTIN.
The count of 250 is right and holds today, but **377 was the product count, not the offer
count** — the correct denominator is 408 offers. The page-level figure, which is what decides
Merchant-listing eligibility per product, is **221 of 376**. The catalogue has also moved since
that audit (one product drafted in R-012, four barcodes normalised in R-015), so the two
readings are not a clean tie-out and today's supersedes.

**Scan validated before use.** This project was previously caught out by a related-product
carousel injecting another product's data into a page. Ten products known to have no barcode
were checked individually and all ten correctly reported nothing; four known-good controls all
reported their real codes. No carousel contamination.

### Top brands by impressions at stake

| Brand | Offers | Products | 90-day impressions |
|---|---|---|---|
| Maybe Sammy | 18 | 9 | **614** |
| Chandon | 1 | 1 | 352 |
| Brown Brothers | 3 | 3 | 294 |
| Piper-Heidsieck | 1 | 1 | 231 |
| The Absolut Company | 3 | 1 | 210 |
| Curatif | 15 | 5 | 198 |
| Bundaberg Distilling Company | 2 | 2 | 171 |
| Woodford Reserve Distillery | 1 | 1 | 165 |
| Karu Distillery | 14 | 14 | 156 |
| Bellarine Distillery | 2 | 1 | 144 |

3,562 impressions in 90 days sit on products with no GTIN. **67 of the 138 brands have at least
one impression; 131 of the 255 offers have none at all**, so roughly half the list is
housekeeping rather than recoverable traffic — worth doing, but not the part to start with.

### Two things the grouping cannot do, said plainly

1. **Shopify holds no supplier or distributor field.** The grouping is by `vendor`, which on
   this store is the **brand or producer**, not who invoices it. Brands do cluster by
   distributor agency in practice, but this project has no record of which agency carries what
   and will not guess, so no distributor names appear anywhere in the file.
2. **The fastest route is probably not the suppliers at all.** The barcode is printed on every
   bottle on the shelf. Reading 225 labels in the shop almost certainly beats chasing 138
   brands for price files — and it is the only method that confirms the code matches the stock
   actually held, which is the same standard applied to the Tequila Blu identification.

### Data-integrity cautions built into the file

- **28 rows are multipacks** (4-packs, cartons, cases). Each needs its **own** barcode — usually
  a separate EAN-13 on the outer, or an ITF-14 case code. **Reusing the single-unit GTIN across
  pack sizes publishes conflicting offers for one GTIN** and is worse than leaving it blank.
- **7 rows sit on the 4 partially covered pages** (`absolut-vodka`, `curatif-negroni`,
  `curatif-pina-colada`, `maybe-sammy-lychee-martini`). A page-level scan cannot say which
  variant holds the existing code, so every variant is listed with the codes already present,
  and only the genuinely empty ones should be filled.
- 220 rows are plain single bottles with no caution — the straightforward part of the job.

### What finishing it is worth, honestly

Merchant listings are measured in this dataset at **25.71% CTR from position 3.34** against
**0.28% at 51.57** for product snippets. Entering barcodes makes the remaining 225 products
*eligible* for that surface. It does not guarantee placement, and nothing here forecasts clicks
or revenue from doing it. What can be said is that eligibility is currently the binding
constraint, it costs nothing to remove, and it needs no access this project is waiting on.
