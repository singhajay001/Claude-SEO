# Baseline metrics — 2026-12-20

## Search performance: **NOT AVAILABLE**

| Source | State |
|---|---|
| Google Search Console | **NOT AVAILABLE** — `Service account key file no longer exists at /root/.config/search-console-mcp/service-account.json` |
| Bing Webmaster Tools | **NOT AVAILABLE** — no account configured |
| Ahrefs | **NOT AVAILABLE for this domain** — connected, but `subscription: "Free, billed monthly"`, `units_limit_workspace: 0`. Only `public-domain-rating-free` is callable; no keyword, volume, ranking or backlink endpoint. |
| OpenRush | **NOT AVAILABLE** — `inspect_domain`, `discover_competitors` and `inspect_backlinks` each returned **HTTP 402 Insufficient credits**. Tools are present and need no connection; they need credits, which is a spend, so none was bought. |
| GA4 | **NOT CONFIGURED** in this session |
| Shopify order/session analytics | **NOT PULLED** — out of scope of the granted read surface for this pass |

**No impressions, clicks, CTR, average position, landing-page sessions, conversion rate or
revenue baseline exists for this project.** No such figure appears anywhere in these artifacts.
This is the single biggest measurement gap: without it, cannibalisation can only be inferred
from page structure rather than demonstrated from query data, and the 30/60/90-day plan has no
"before" to compare against. **Restoring GSC access should precede the next pass.**

## Field Core Web Vitals (CrUX): **NOT AVAILABLE**

Retried on 2026-12-20 after the first HTTP 429. Still rate-limited: *"PageSpeed Insights rate
limit exceeded. You are using the free tier which is limited to ~100 queries/day."* A
`PAGESPEED_API_KEY` would raise this to 25,000/day and is free to obtain — recorded in
`OWNER_DECISIONS.md`.

PageSpeed Insights API returned **HTTP 429 — quota exhausted** on the shared keyless quota.
No field LCP / INP / CLS. The numbers below are **lab** data and must not be read as field data.

## Lab performance — Lighthouse 13.9.1, mobile emulation, 2026-12-20

| Template | URL | Perf | A11y | Best prac. | SEO | LCP | TBT | CLS |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Homepage | `/` | **78** | 100 | 96 | **100** | 3.9 s | 370 ms | **0** |
| Delivery hub | `/pages/delivery` | **95** | 97 | 96 | **100** | 2.5 s | 150 ms | **0** |
| Collection | `/collections/whisky` | **96** | 99 | 96 | **100** | 2.1 s | 180 ms | **0** |
| Product | `/products/talisker-skye` | **92** | 100 | 96 | **100** | 3.1 s | 140 ms | **0** |
| Article | `/blogs/news/whisky-explained` | **96** | 100 | 96 | **100** | 1.3 s | 210 ms | **0** |

**SEO 100/100 on every template. CLS 0 on every template.**

### Measurement caveat — read before trusting these numbers

This sandbox's network policy blocked 20 outbound connections during the runs:
`otlp-http-production.shopifysvc.com` (×11), `monorail-edge.shopifysvc.com` (×4),
`shop.app` (×4), `fonts.shopifycdn.com` (×1).

Consequences:
- **`errors-in-console` scored 0.00 on all five pages. This is an artefact of the blocked
  hosts, not a site defect.** Every logged error is `ERR_TUNNEL_CONNECTION_FAILED` against those
  domains. It is **not** reported as a finding.
- Blocking Shopify telemetry and `shop.app` removes third-party work real users incur, so these
  scores may be **optimistic**.
- `fonts.shopifycdn.com` was blocked, so webfont loading — and therefore any font-driven
  layout shift and the colour-contrast measurement — did not reflect production exactly.

Re-run from an unrestricted network before treating any figure here as a true baseline.

### Real bottlenecks (consistent across templates)

| Issue | Scale | Fix location |
|---|---|---|
| Homepage LCP 3.9 s | worst template by 0.8 s | theme — hero priority |
| Unused JavaScript | ~59–63 KiB every page | theme / apps |
| Render-blocking resources | 30–130 ms | theme |
| Main-thread work | 2.3–4.3 s | theme / apps |
| Legacy JavaScript | ~8 KiB every page | theme |
| Time to Interactive | 6.9–7.4 s | theme |

**All of these require theme file access, which is not granted.** None was attempted.

### Accessibility defects (real, reproducible)

1. **Colour contrast 1.01:1** on `/pages/delivery` — `#111110` foreground on `#131312`
   background, i.e. effectively invisible. Affects `label.field__label` in the footer
   newsletter form (sitewide) and `span.cursor-pointer` inside `button.group`. WCAG AA needs
   4.5:1. **Theme CSS — BLOCKED.**
2. **Invalid heading order** on `/collections/whisky` — product cards emit
   `h3.sh-card__name` with no intervening `<h2>`. **Theme template — BLOCKED.**
