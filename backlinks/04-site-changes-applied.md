# Site changes applied — 2026-12-01

What was actually changed in code, where, and what is still outstanding. Companion to
`00-baseline-audit.md`, which is why these changes were made.

## Where the changes went

**`singhajay001/trafalgar-supermarket`**, branch `claude/backlinks-link-building-r9eqiy`,
commit `ff4b30a`. This is the custom React/Vite storefront app.

**It is not the live website.** `trafalgarsupermarket.com.au` currently serves a
Foodlink-hosted store (`myfoodlink.com`), which is a separate platform this repo does not
control — and which was returning HTTP 502 throughout this work. Everything below improves the
app; **none of it reaches customers until either the app is deployed to the domain, or the same
corrections are made in the Foodlink store.** That is the top row of `targets.csv` now.

## Fixed

| Problem found | Fix |
|---|---|
| OG/Twitter URLs pointed at `trafalgar-supermarket.replit.app`, a dev host. No canonical tag anywhere. | Canonical URL on every route, OG/Twitter mirrored to match, trailing-slash form consistent between static HTML, runtime tags and sitemap |
| Checkout pages published `123 Main Street, Trafalgar, VIC 3824` — a placeholder for a town 900 km away in Victoria — plus opening hours of `8am-8pm (Mon-Sat), 9am-7pm (Sun)` that the store does not keep | All three occurrences replaced with the real address and the real hours (9am–9pm, 7 days). A click-and-collect customer was being given the wrong address *and* the wrong hours |
| Contact email `info@trafalgar-supermarket.com` in the admin content manager | Replaced with the business address |
| No structured data | `GroceryStore` with a `LiquorStore` department and a `WebSite` node, in both static HTML and a reusable builder |
| No robots.txt, no sitemap | Both added, built from the router's real route list |
| Only 2 of 7 public pages set a title; none set a canonical | `<Seo>` component on all 7 |
| `/home-old`, `/liquor-old`, `/liquor-styled` were crawlable duplicates of live pages | `noindex` plus robots.txt `Disallow` |
| Login variants, content-editor routes and websocket test routes crawlable | Disallowed in robots.txt |
| Business details hardcoded in 6+ files, drifting apart | One source of truth: `client/src/lib/business-info.ts` |
| Repo had no `.gitignore` | Added |

### A trap worth recording
`/` serves `WoolworthsStyledHome` and `/liquor` serves `BWSEnhancedPage` — not `home-page.tsx`
and `liquor-page.tsx`, which are the superseded `-old` routes. The first pass instrumented the
wrong components; headless-browser verification caught it. Check `App.tsx` route bindings before
editing a page in this repo, because several pages have near-identical names.

Related: page components return early while their product query loads, which skipped the head
tags entirely. `<Seo>` is now emitted in the loading and error branches too.

## Verified, not assumed

- Production build passes (`vite build`).
- Typecheck adds no new errors: 185 pre-existing project-wide, **0 in any touched file**.
- Head tags, canonical URLs, robots directives and JSON-LD confirmed on all 7 public routes by
  loading the production build in headless Chromium. `og:url` equals the canonical on every route.
- JSON-LD parses as valid JSON and survives the build.

## Outstanding — owner decisions

Two values are flagged in `business-info.ts` and need confirming:

1. **Phone.** Set to the landline **(02) 9868 1070**, which is what the live About Us page and
   ~8 external directory listings already show. The app previously showed the mobile
   **0452 480 487**. If the mobile is the correct public number, say so — but changing it means
   redoing every external citation.
2. **Founding year.** Set to **1984** per the live About Us page. This codebase said 1985.

## Outstanding — technical

- **Apply the same corrections to the live Foodlink store.** Highest priority; the app fixes do
  not reach it.
- **The 502 on `trafalgarsupermarket.com.au`.** Still the blocking issue for all link building.
- **Decide the canonical domain** and 301 `trafalgar.net.au` to it. The code assumes
  `trafalgarsupermarket.com.au`.
- **Add `geo` coordinates and `sameAs` URLs** to the structured data, from the verified Google
  Business Profile. Both were deliberately left out rather than guessed — approximate
  coordinates and invented profile URLs are worse than their absence.
- **Submit `sitemap.xml`** in Search Console once GSC is reconnected and the site returns 200.
- **Server-side rendering or prerendering** if organic search becomes a priority. This app is
  client-rendered, so Google will execute the JS and see the per-page tags, but most other
  crawlers and social unfurlers will only ever see `client/index.html`. That fallback has been
  made accurate for the home page, which is the honest interim fix, not a substitute.
