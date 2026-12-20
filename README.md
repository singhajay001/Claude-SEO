# Claude-SEO

SEO working repository covering two related businesses under the same ownership.

| Project | Domain | Directory |
|---|---|---|
| **Trafalgar Supermarket & Cellars** (Shop 5/1 Trafalgar Pl, Marsfield NSW 2122) | `trafalgarsupermarket.com.au` | [`backlinks/`](backlinks/) |
| **SPIRITHAUS** — online spirits and wine, NSW delivery | `spirithaus.com.au` | [`spirithaus/`](spirithaus/) |

---

## SPIRITHAUS — Project ORGANIC 48 (2026-12-20)

Full SEO and storefront audit, baseline and evidence pack. **Start at
[`spirithaus/OWNER_DECISIONS.md`](spirithaus/OWNER_DECISIONS.md) — 10 decisions, 3 of them P0.**

- 489 URLs crawled; **461 needed no change**, evidenced per URL. The technical baseline is strong:
  0 missing or duplicate titles, 0 H1 problems, 0 missing canonicals, 0 broken internal links,
  SEO 100/100 on 5 Lighthouse templates, and 0 price/availability mismatches across 377 product schemas.
- **3 × P0, all in live legal documents** — a leaked `[NOTE TO MERCHANT: …]`, 6 unfilled
  `[INSERT …]` placeholders, a self-contradicting refund policy (30 vs 14 days), and raw Markdown
  rendering with a broken link.
- **1 change deployed:** the contact page, whose body was empty.
- **8 in-stock products have no product photograph.**
- No GSC / GA4 / CrUX access, so **no organic baseline exists** — and none was invented.

---

## Trafalgar Supermarket & Cellars — backlinks

## Contents

| Path | What it is |
|---|---|
| [`backlinks/00-baseline-audit.md`](backlinks/00-baseline-audit.md) | Measured backlink baseline, tooling limits, and the two blockers found (site down, NAP conflicts) |
| [`backlinks/01-link-building-plan.md`](backlinks/01-link-building-plan.md) | Phased plan: prerequisites → citations → local/community links → linkable content |
| [`backlinks/02-gov-edu-backlinks.md`](backlinks/02-gov-edu-backlinks.md) | What `.gov.au` / `.edu.au` links actually require, which "gov backlink" offers are fiction, and the 2–3 that are real here |
| [`backlinks/03-outreach-templates.md`](backlinks/03-outreach-templates.md) | Seven ready-to-send outreach emails |
| [`backlinks/targets.csv`](backlinks/targets.csv) | 40-row tracker: target, DR, effort, cost, contact, status |
| [`backlinks/nap.md`](backlinks/nap.md) | Canonical name/address/phone — **has unresolved conflicts to decide** |
| [`backlinks/measurements-2026-12-01.md`](backlinks/measurements-2026-12-01.md) | Raw tool readings, for diffing at the next review |

## Headline findings (2026-12-01)

1. **0 referring domains, DR 0.** No backlink profile exists yet. Starting line, not a penalty.
2. **The website is returning HTTP 502.** The Foodlink-hosted store is down. This blocks everything else —
   links to a dead domain pass no value and directory submissions fail their site check.
3. **Two live domains** (`trafalgarsupermarket.com.au` and `trafalgar.net.au`) and **conflicting phone and
   email** across the codebase and the directory listings. Fix before building citations.
4. **Real gov/edu opportunities exist but are few:** Kent Road Public School P&C (`.nsw.gov.au`, 500 m
   away), Macquarie University sponsorship (`.edu.au`, campus ~1.5 km), City of Ryde Community Directory.
   Expect 1–3 such links a quarter — that is the honest ceiling for this business type.

## Measurement constraints

- **Ahrefs is on the Free plan** — Site Explorer returns `Insufficient plan`; only the public Domain Rating
  endpoint works. With 0 referring domains there is nothing link-level for it to show yet, but a paid seat
  will be needed to track progress in detail.
- **Search Console is not connected** to this session (missing service-account key; no Bing account).
  Reconnecting it is the highest-value measurement fix.
