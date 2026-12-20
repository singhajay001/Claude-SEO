# SPIRITHAUS — SEO & storefront project

Working directory for **SPIRITHAUS** (`www.spirithaus.com.au`), a NSW online spirits and wine
retailer trading under NSW packaged liquor licence LIQP700301260.

> Separate from the `backlinks/` directory at the repo root, which covers
> **Trafalgar Supermarket & Cellars** (`trafalgarsupermarket.com.au`) — a related business under
> the same ownership, but a different domain, catalog and project.

## Read in this order

1. **[`final_report.md`](final_report.md)** — what was found, what shipped, what is blocked.
2. **[`OWNER_DECISIONS.md`](OWNER_DECISIONS.md)** — the decision list. **Two P0s are now resolved; one paste into Shopify admin is still outstanding.** Start here if you only read one file.
3. [`STATUS.md`](STATUS.md) — current state, next actions, how to resume.

## Reference

| Path | What it is |
|---|---|
| [`PROJECT_CHARTER.md`](PROJECT_CHARTER.md) | Scope, verified access, decision rights |
| [`technical_audit.md`](technical_audit.md) | Crawl findings, catalog reconciliation, structured data |
| [`baseline_metrics.md`](baseline_metrics.md) | Lighthouse baseline + what is NOT AVAILABLE |
| [`qa_results.md`](qa_results.md) | 12 gates, tests run, limits of the QA |
| [`release_manifest.md`](release_manifest.md) | Shipped / held / blocked |
| [`rollback.md`](rollback.md) | The single revert mutation |
| [`competitor_gap.md`](competitor_gap.md) | Part 1: feature/trust gap vs 3 verified peers + why no keyword gap exists. Part 2: named-competitor benchmark (Kent Street Cellars, Dan Murphy's, Nicks, Bains Liquor) incl. 3 claims about SPIRITHAUS that did not survive checking |
| [`product_imagery.md`](product_imagery.md) | The 8 products with no photograph: rights evidenced **0 of 8**, two packaging traps, and 3 product-copy claims checked against producers (2 fixed, 1 refuted) |
| [`photography_register.md`](photography_register.md) | Shot-by-shot register for the 8 products: exact SKU, **barcode**, volume, front/rear label and packaging requirements |
| [`closure_review.md`](closure_review.md) | Independent review of every deliverable, **three corrections to my own conclusions**, and the ranked outstanding opportunities |
| [`permissions_restore.md`](permissions_restore.md) | Exact steps to restore the legal-policy and theme permissions, and the 8 fixes queued behind them |
| [`patches/`](patches/) | Ready-to-apply policy patches, incl. the Terms of Service **edit list** |
| [`data/`](data/) | 489-URL inventory, page plan, keyword map, product manifest, claim sources, raw crawl |
| [`tools/crawl.py`](tools/crawl.py) | The crawler, so the numbers can be re-derived |
| [`tools/verify_policies.py`](tools/verify_policies.py) | Re-checks the 3 legal documents live; run after pasting |
| `data/gsc/` | Google Search Console *Performance on Search* export supplied by the owner 2026-12-20, parsed to CSV: Chart (daily), Queries, Pages, Countries, Devices, Search appearance, Filters. Web search, 2026-09-24 to 2026-12-18. The measured basis for `baseline_metrics.md` and the four `gsc_*` columns in `keyword_map.csv` |
| `data/barcode_gap_by_supplier.csv` | Fill-in worksheet: 255 offers across 225 products and 138 brands that emit no `gtin13`, so are ineligible for free Merchant listings. Grouped by brand (Shopify holds no supplier field) and sorted by Search Console impressions at stake. Carries cautions for multipacks and partially covered pages |

## Headline findings (2026-12-20)

1. **The technical baseline is strong.** 0 missing/duplicate titles, 0 H1 problems, 0 missing
   canonicals, 0 broken internal links, SEO 100/100 on 5 templates, and product offer schema
   that matches live prices and stock with **0 mismatches across 377 products**.
   **461 of 489 URLs needed no change** — evidenced per URL, not assumed.
2. **Three P0 defects, all in live legal documents.** **Two are now resolved** — the owner
   supplied a replacement Returns & Refunds policy, deployed and live at `/pages/returns`,
   which removes the 30-vs-14-day contradiction, the `[INSERT RETURN ADDRESS]` placeholder, the
   EU cooling-off clause and the raw-Markdown rendering. **Still open:**
   `/policies/refund-policy` and `/policies/terms-of-service` are Shopify *policy* records, and
   `shopPolicyUpdate` is denied for lack of the `write_legal_policies` scope — so the
   checkout-linked copies must be pasted in admin from
   [`patches/refund_policy_PASTE_INTO_ADMIN.html`](patches/refund_policy_PASTE_INTO_ADMIN.html).
   Terms of Service still publishes an internal `[NOTE TO MERCHANT: …]` note, 5 unfilled
   `[INSERT …]` placeholders and 4 dead `[LINK]`s, and cites **U.S.** IP law and a **VAT
   number** for an Australian business.
3. **The contact page had an empty body.** 10 words, no email, no licence, no business identity —
   while its meta description promised all three. **Fixed and live.**
4. **8 in-stock products have no product photograph**, only a 256×256 site icon — including
   Patrón Silver at $85.99.
5. **One connector permission blocks the entire remaining technical backlog**: homepage
   LCP 3.9 s, colour contrast of **1.01:1**, invalid heading order, and an unlinked
   `Organization`/`LiquorStore` schema graph.

## Constraints honoured

Zero price, stock, SKU, variant, tax, payment, checkout or customer-data writes. No invented
phone numbers, addresses, ratings, reviews, awards, GTINs or pickup availability. No generated
substitute product photography. No redirect, robots.txt, sitemap or `noindex` change. No theme
published. No order placed. **Two production writes in total** — both page bodies, both fully reversible from captured
verbatim snapshots.

## Measurement constraints

- **Google Search Console: NOT AVAILABLE** — service-account key missing. No organic baseline exists.
- **Bing Webmaster Tools: NOT AVAILABLE** — no account configured.
- **Ahrefs: NOT AVAILABLE for this domain** — connected, but plan is `Free` with
  `units_limit_workspace: 0`. Only `public-domain-rating-free` works; no keyword, volume or
  ranking endpoint can be called.
- **OpenRush: NOT AVAILABLE** — tools exist and need no connection, but every call returned
  **HTTP 402 Insufficient credits**. Credits are a spend, so none was purchased.
- **GA4: NOT CONFIGURED** in this session.
- **CrUX field data: NOT AVAILABLE** — PageSpeed Insights API quota exhausted (HTTP 429);
  retried 2026-12-20 and still rate-limited.
- **Shopify theme files: ACCESS DENIED** — connector needs reconnecting with theme permissions.
- **Shopify legal policies: ACCESS DENIED** — `shopPolicyUpdate` requires the
  `write_legal_policies` scope. Policy records must be edited by hand in admin.
- Lighthouse ran with `fonts.shopifycdn.com`, `shop.app` and Shopify telemetry blocked by the
  execution sandbox, so lab scores may be optimistic.
