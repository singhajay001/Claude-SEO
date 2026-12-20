# SPIRITHAUS — Project ORGANIC 48 — Final report

**Date:** 2026-12-20 · **Store:** `www.spirithaus.com.au` · **Platform:** Shopify Basic, AUD, Australia/Sydney

---

## 1. Executive summary

**The brief expected a site in poor technical health. It is not.** SPIRITHAUS has already had
serious, competent SEO work done on it: 0 missing titles, 0 duplicate titles, 0 missing or
duplicate H1s, 0 missing canonicals, 0 erroneous `noindex`, 0 broken internal links, SEO 100/100
on all five Lighthouse templates, 377/377 products carrying accurate `Product`+`Offer` schema
whose prices and availability match live inventory **exactly**, 41/41 collections with specific
hand-written metadata, and 32 articles averaging well over 1,000 words with zero missing alt text.

Most of the page-by-page rewriting the brief asked for would have made this site worse. The
honest finding is that **461 of 489 URLs needed no change**, and that conclusion is backed by
per-URL evidence rather than asserted.

**What is actually wrong is concentrated in three places**, and two of them are more serious than
the brief anticipated:

1. **Three P0 defects, all in live legal policy documents.** The Terms of Service is publishing
   an internal `[NOTE TO MERCHANT: …]` instruction to customers, five unfilled
   `[INSERT …]` placeholders and four dead `[LINK]`s, and asserts **U.S.** intellectual property
   law and a **VAT number** for an Australian business. The refund policy stacks Shopify's
   default template above the owner's authored policy, contradicting it on return window
   (30 vs 14 days), who pays return freight, and refund timing — and carries
   `[INSERT RETURN ADDRESS]` live. Separately, the authored half was **pasted as raw Markdown
   into an HTML field**, so it renders with 9 visible `**bold**` markers, 7 `##` lines as body
   text instead of headings, and one **broken, unclickable link** to the photo-ID page.
2. **The contact page had an empty body** — 10 rendered words, no email, no business identity,
   no licence disclosure, while its own meta description promised all three. **Fixed and live.**
3. **Eight in-stock products are being sold with a 256×256 site icon in place of a product
   photograph**, including Patrón Silver at $85.99. This makes them ineligible for product rich
   results and suppresses conversion. It cannot be fixed without real photography.

**Two changes were deployed.** The owner then supplied a replacement Returns & Refunds policy,
which resolves P0s #1 and #3 outright; it is live at `/pages/returns`. What remains is blocked on
**two** connector permissions — `write_legal_policies` for the policy records, theme access for
everything else — or awaiting a decision.

---

## 2. Counts, reconciled

| Measure | Count |
|---|---|
| URLs discovered and crawled | **489** |
| → HTTP 200 | **486** |
| → HTTP 404 | **3** (unconfigured Shopify policy slots — correct, not broken) |
| URLs with an individual row in `page_plan.csv` | **489 / 489 (100%)** |
| **Changed and deployed** | **2** |
| **Verified, no change needed** | **459** |
| **Proposed, awaiting a yes** | **15** (junk gallery image on 15 products) |
| **Blocked — owner decision** | **9** |
| **Blocked — access not granted** | **4** |
| Priority: P0 / P1 / P2 | **1 / 11 / 477** (URL-level; 3 distinct P0 *defects* sit on 1 URL pair) |

### Catalog — fully reconciled, no discrepancy

| Source | Products |
|---|---|
| Shopify `productsCount` | **437** |
| → `status:active` | **377** |
| → `status:draft` | **60** |
| → `status:archived` | 0 |
| `sitemap_products_1.xml` | **377** |
| `/products.json` | **377** |
| Crawled HTTP 200 | **377** |

437 = 377 + 60. The 60 drafts are correctly excluded. The brief's "258 items" is a homepage
display figure, not a catalog count. Collections 41 = 41 = 41. Pages 29 = 29. Articles 32 + 1 index.

---

## 3. What was deployed

### `/pages/returns` — owner-supplied Returns & Refunds policy

`gid://shopify/Page/133808652534`, field `body` only. The earlier authored policy (451 words) →
the owner's replacement (612 words, 9 × H2). Verified live with **zero** `[INSERT …]`
placeholders, **zero** literal Markdown artefacts, no 30-day claim, no EU cooling-off clause and
no "with tags" language.

Two changes were made when rendering the supplied text, both disclosed in `OWNER_DECISIONS.md` §1:
the Delivery and Photo ID policies it names were hyperlinked, and the licence number was appended
to the `SPIRITHAUS PTY LTD` line to match every other page.

Two deliberate **reductions** in the new policy are flagged for confirmation, not changed:
change-of-mind remedy moves from a **refund** to **exchange or store credit**, and the damage
notification window moves from **7 days** to **preferably 48 hours**. Both are lawful and the text
expressly preserves statutory rights.

Nothing was lost: the **$9.95 redelivery fee** and the "refund the goods, retain the delivery fee"
term, previously on this page, are already stated in full on `/pages/photo-id-on-delivery`.

**`/policies/refund-policy` was NOT updated.** `shopPolicyUpdate` returned
*"Access denied … Required access: `write_legal_policies` access scope."* Nothing was written. That
record is the copy linked from **checkout**, so until the owner pastes
`patches/refund_policy_PASTE_INTO_ADMIN.html` into
[Settings → Policies](https://admin.shopify.com/store/1312wd-hk/settings/legal), the two documents
still disagree.

### `/pages/contact` — `gid://shopify/Page/133326209270`, field `body` only.
Empty string → 317 rendered words, 5 × H2, 5 internal links. Verified live by fresh fetch.
No other field touched. Rollback is one mutation restoring `body:""`.

Every fact on the new page was already published by the owner elsewhere on the site, and is
traced claim-by-claim in `data/content_sources.csv`. **Six candidate facts were deliberately
omitted as unverifiable**, including any phone number — because a sweep of all 486 live pages
found that **no phone number is published anywhere on this site**.

Full detail: `release_manifest.md`.

---

## 4. What was found and not changed, with evidence

| Finding | Evidence | Why not changed |
|---|---|---|
| `/policies/terms-of-service`: leaked `[NOTE TO MERCHANT]`, 5 × `[INSERT …]`, 4 × `[LINK]`, U.S. IP law, VAT number | regex sweep of the live page | `shopPolicyUpdate` **denied** — `write_legal_policies` scope not granted. Must be pasted in admin. |
| `/policies/refund-policy` still contradictory | same denial | Owner-supplied replacement is ready to paste; the page copy is already live |
| 8 products with no photograph | JSON-LD `image` array contains only `icon-256-256-*.png`; Admin media confirms no other asset | Fabricating product photography is prohibited |
| Homepage LCP 3.9 s, perf 78 | Lighthouse mobile, worst of 5 templates by 0.8 s | Theme access denied |
| Colour contrast **1.01:1** | axe via Lighthouse: `#111110` on `#131312`, footer newsletter label + a button span | Theme CSS — access denied |
| Invalid heading order | `h3.sh-card__name` with no intervening `<h2>` on collection cards | Theme template — access denied |
| `Organization` and `LiquorStore` are unlinked JSON-LD nodes | Homepage has both; `Organization` has no `@id`, so `sameAs` never attaches to the licensed entity | Theme — access denied |
| `/collections/specials` empty but indexable | Admin `productsCount` = 0, published, in sitemap | Rule-driven; unpublishing risks it staying hidden |
| 250/377 offers without GTIN/MPN | Offer audit | Not invented |
| Two Terms and two Privacy documents live | 8-gram overlap 0.000 and 0.001 — genuinely different | Legal question: which governs? |
| Regional page overlap 0.31–0.34 | 8-gram Jaccard across 13 region pages | Shared Australia Post terms are honest; consolidating without GSC data would be guesswork |

### Verified as correct, explicitly not a defect

The `LiquorStore` markup naming **Trafalgar Cellars of Marsfield, Marsfield NSW 2122** under
licence **LIQP700301260** was independently corroborated and is genuine. The differing Shopify
shop-record address (Box Hill NSW 2765) is an administrative address, not a contradiction.
`/pages/delivery` states the relationship explicitly. **No change made, and none needed.**

`/pages/delivery` itself is excellent and was left alone: it correctly separates same-day
*dispatch* from delivery, states the 5am–11pm licence condition, and names the difference
between the metro photo-ID handover and the Australia Post signature rather than blurring them.

---

## 5. Measurement baseline

**There is no organic search baseline.** Google Search Console (service-account key missing),
Bing Webmaster Tools (no account), GA4 (not configured) and CrUX field data (PSI quota
exhausted, HTTP 429) were all unavailable. **No impressions, clicks, CTR, position, session,
conversion or revenue figure appears anywhere in these artifacts, and none was invented.**

Lab performance was captured for five templates and is in `baseline_metrics.md`, **with the
caveat that this sandbox blocked `fonts.shopifycdn.com`, `shop.app` and Shopify telemetry
during the runs**, so the scores may be optimistic and the `errors-in-console` failure is a
measurement artefact rather than a site defect.

Restoring GSC access is the highest-value next step after the policy decisions. Without it,
cannibalisation can only be inferred from structure, and the plan below has no "before".

---

## 6. 30 / 60 / 90-day framework

No ranking, traffic or revenue outcome is promised. Nothing below is a prediction.

**First 24–72 hours after any further release** — crawl errors, the changed URLs, age gate,
add-to-cart, analytics events, order continuity.

**Day 7** — once GSC is restored: indexing and crawl status, whether `/pages/contact` is indexed,
coverage of the 13 region pages.

**Day 30** — compare equivalent date ranges and days of week. Organic non-brand clicks, position
by query and page, organic sessions, product views, add-to-cart, purchase rate, AOV. Note
seasonality: this window spans Christmas and New Year, which is peak for the category, so a
year-on-year comparison will be more honest than month-on-month.

**Day 60** — expand only where demand is demonstrated. Revisit regional page differentiation
using actual impression data instead of structural inference. Investigate weak conversion on
product pages once the 8 missing photographs exist.

**Day 90** — evaluate organic revenue against the baseline *if one exists by then*. Reprioritise
with the owner.

**Definitions, kept separate:** GSC clicks / impressions / CTR / position are search-surface
metrics. GA4 and Shopify sessions / orders / revenue are site metrics. They are not
interchangeable and are never added together. Conversion = purchases ÷ relevant sessions.
Correlation with a release date is not causation.

---

## 7. Artifact index

| File | Contents |
|---|---|
| `PROJECT_CHARTER.md` | Scope, verified access, decision rights, constraints honoured |
| `STATUS.md` | Current state, next actions, resume instructions, honest note on the 48h frame |
| **`OWNER_DECISIONS.md`** | **Start here — 13 decisions, 3 of them P0** |
| `technical_audit.md` | Crawl findings, catalog reconciliation, structured data, duplication |
| `baseline_metrics.md` | Lighthouse ×5 with caveats; what is NOT AVAILABLE and why |
| `competitor_gap.md` | Feature/trust gap vs 3 peers verified by page fetch; why no keyword gap exists |
| `qa_results.md` | 12 gates with verdicts, tests actually run, and the limits of this QA |
| `release_manifest.md` | What shipped, what is held, what is blocked |
| `rollback.md` | The single revert mutation; proof nothing else was written |
| `patches/refund_policy.md` | Ready-to-apply patch, Options A and B |
| `patches/terms_of_service.md` | Placeholder resolution, verified values, open questions |
| `patches/terms_of_service_EDIT_LIST.md` | Exact find/replace edits for the Terms of Service |
| `data/url_inventory.csv` | 489 URLs × 19 crawl fields |
| `data/page_plan.csv` | 489 rows: action, rationale, old, new, evidence, rollback key, status |
| `data/keyword_map.csv` | 489 rows: theme, intent, derivation basis; demand columns NOT AVAILABLE |
| `data/product_change_manifest.csv` | 377 rows: per-product issue, action, status; zero fields written |
| `data/content_sources.csv` | 14 claims: 8 verified and used, 6 omitted as unverifiable |
| `data/policy_bodies_before_2026-12-20.json` | Verbatim pre-change refund policy body |
| `data/raw_crawl_2026-12-20.csv` | Raw crawl output |
| `tools/crawl.py` | The crawler, so every number here can be re-derived |
| `tools/verify_policies.py` | Live re-check of the 3 legal documents; 7/26 pass today |

---

## 8. The one-line version

The site was in much better shape than the brief assumed, so the valuable work turned out to be
**finding the three live legal-document defects nobody had noticed** — a leaked
`[NOTE TO MERCHANT]`, six unfilled placeholders and a refund policy that contradicted itself —
**filling an empty contact page**, **deploying the owner's replacement returns policy**, and
**proving with per-URL evidence that the other 459 pages should be left alone.**

One two-minute manual paste still stands between the store and a consistent returns policy at
checkout.
