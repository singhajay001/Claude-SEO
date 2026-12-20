# SPIRITHAUS — Project ORGANIC 48 — Charter

| | |
|---|---|
| **Store** | SPIRITHAUS — `www.spirithaus.com.au` (`1312wd-hk.myshopify.com`) |
| **Legal entity** | SPIRITHAUS PTY LTD, ABN 97 701 853 483 (ACN 701 853 483) |
| **Licence** | NSW packaged liquor licence **LIQP700301260**, held by Trafalgar Cellars of Marsfield, Marsfield NSW 2122 — *independently verified* |
| **Platform** | Shopify, Basic plan, AUD, Australia/Sydney |
| **Live theme** | `spirithaus-theme/main` — `gid://shopify/OnlineStoreTheme/161468449014` |
| **Kickoff** | 2026-12-20 (session start) |
| **Market** | Adults 18+, New South Wales only. No interstate delivery. |

## Verified access at kickoff

| Capability | State | Consequence |
|---|---|---|
| Shopify Admin API — read | **GRANTED** | Full catalog, collection, page, policy and theme-metadata reads |
| Shopify Admin API — write (pages/collections/products/SEO) | **GRANTED** | Content and metadata fixes deployable |
| Shopify **theme files** (`theme_bash`/`theme_commit`) | **DENIED** — *"This connector requires additional permissions"* | Template, CSS, JSON-LD-graph and hero-performance fixes are **blocked** |
| Google Search Console | **DENIED** — service-account key missing | **No** impressions / clicks / CTR / position baseline |
| Bing Webmaster Tools | **DENIED** — no account configured | No Bing baseline |
| GA4 | **NOT CONFIGURED** in this session | No sessions / conversion / revenue baseline |
| PageSpeed Insights API (CrUX field data) | **QUOTA EXHAUSTED** (HTTP 429, shared keyless quota) | **No field Core Web Vitals.** Lab data only. |
| Public site crawl | **GRANTED** | 489 URLs crawled |
| Ahrefs | Free plan | Public Domain Rating only; Site Explorer returns `Insufficient plan` |

## Decision rights

Applied autonomously: content and metadata on Shopify resources where the change is
additive or corrects a demonstrable defect, is reversible, and introduces no new claim.

Escalated to owner: anything changing consumer-facing legal or commercial terms, any claim
that cannot be verified from an owner-published source, deletion of records, and anything
requiring access not granted. See `OWNER_DECISIONS.md`.

## Standing constraints honoured

- No price, stock, SKU, variant, tax, payment, checkout or customer-data changes. **Zero made.**
- No invented phone numbers, addresses, ratings, reviews, awards, GTINs, testimonials or pickup availability.
- No generated substitute product photography.
- No new pages created. No existing page deleted. No redirects added or removed (4 pre-existing, untouched).
- No robots.txt, sitemap or sitewide noindex changes.
