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

17 decisions in `OWNER_DECISIONS.md`. The ones that actually block work:

- **#14 `tequila-blu` identity** — blocks that product page entirely
- **#16 photograph route** for the 8 products — rights evidenced **0 of 8**; self-shooting
  is free and probably faster
- **#15 `patron-xo-cafe`** — discontinued; whether to say so, and actual volume in stock
- **#17 RTDs in `/collections/whisky`** — free, no access needed, purely merchandising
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
