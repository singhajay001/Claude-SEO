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
