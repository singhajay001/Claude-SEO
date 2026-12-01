# Backlink baseline audit — trafalgarsupermarket.com.au

**Measured:** 2026-12-01 (UTC). **Business:** Trafalgar Supermarket & Cellars, Shop 5/1 Trafalgar Pl,
Marsfield NSW 2122. **Analyst note:** every number below is a tool reading, with the tool named. Where a
fact came from a search-result summary rather than a tool I could query directly, it is labelled *reported*.

---

## 1. Headline: there is no backlink profile to audit

| Metric | Value | Source |
|---|---|---|
| Ahrefs Domain Rating — `trafalgarsupermarket.com.au` | **0.0** | Ahrefs public DR API, 2026-12-01 |
| Ahrefs Domain Rating — `trafalgar.net.au` (second domain) | **0.8** | Ahrefs public DR API, 2026-12-01 |
| Referring domains (cross-engine backlink index) | **0** | OpenRush `inspect_backlinks`, 12:25:27Z |
| Total backlinks | **0** | OpenRush `inspect_backlinks` |
| Anchor-text rows | **0** | OpenRush `inspect_backlinks` |
| Domain authority / spam score | **null** (nothing indexed) | OpenRush `inspect_backlinks` |

`total_available: 0` — this is not a truncated list. The backlink index holds nothing for this domain.

DR 0 with 0 referring domains is the normal reading for a domain that has never been linked from an
indexed page. It is a starting line, not a penalty.

### Tooling limits you should know about
- **Ahrefs Site Explorer is not available on this key.** The workspace is on the *Free* plan; every Site
  Explorer call (`backlinks-stats`, `referring-domains`, `all-backlinks`, `anchors`) returns
  `{"error": "Insufficient plan"}`. Only the public DR endpoint works. So DR and the OpenRush index are
  the whole picture — a paid Ahrefs or Semrush seat would add link-level detail, but with 0 referring
  domains there is currently nothing for it to show.
- **Search Console is not connected to this session.** The MCP server reports its service-account key is
  missing (`/root/.config/search-console-mcp/service-account.json` no longer exists) and no Bing Webmaster
  account is configured. Reconnecting it is the single highest-value fix for measurement, because GSC's
  Links report is the only free source of truth for links Google actually counts.

---

## 2. Blocker found: the website is down

| Check | Result |
|---|---|
| `https://trafalgarsupermarket.com.au/` | **HTTP 502 Bad Gateway** (6 attempts over ~4 min, 12:25–12:28Z) |
| `https://www.trafalgarsupermarket.com.au/` | 302 → apex → 502 |
| `http://trafalgarsupermarket.com.au/` | 302 → https → 502 |
| DNS | `103.29.64.238`; `www` resolves alongside `trafalgar-grocery.custom-ssl.myfoodlink.com` |

The public site is hosted on **Foodlink** (`myfoodlink.com`, the online-ordering platform used by
independent Australian grocers) and is returning 502 at the edge. Search engines had indexed real pages on
it — `/pages/about-us` appears in search results — so this is a current outage, not an empty domain.

**This gates everything else.** A link earned while the target 502s passes no value, directory submissions
fail their automated site check, and Google will progressively drop the indexed pages. Fix the host before
spending a single hour on outreach.

Second issue in the same family: **two live domains for one business.** `trafalgar.net.au` exists (DR 0.8)
and the About Us copy points at `www.trafalgar.net.au`, while the Foodlink store sits on
`trafalgarsupermarket.com.au`. Pick one canonical domain and 301 the other to it, before building links —
otherwise every link you earn is split between two hosts.

---

## 3. What currently mentions the business

No followed editorial links exist. What search turns up is the usual layer of auto-scraped aggregator
listings — built from Google Maps data, not from anything the business submitted:

| Site | DR | Value |
|---|---|---|
| `yelp.com` (Marsfield listing) | 75 (`yelp.com.au`) | Real citation. Claim it. |
| `localitybiz.com` | 37 | Scraper. NAP only. |
| `firmania.biz` | 36 | Scraper. NAP only. |
| `magicpin.com` | 34 | Scraper. Lists the store as *North Epping* — wrong suburb. |
| `aussie-hours.com` | 33 | Scraper. NAP only. |
| `cumaps.net` | 20 | Scraper. NAP only. |
| `aus-places.com` | 0.3 | Worthless. |
| `whereretail.com` | 0.0 | Worthless. |

Treat these as **citations, not links**: they are mostly nofollowed and carry no ranking weight, but they
do feed the consistency signal Google uses to trust a local business's address and phone. Which brings us
to the real finding.

---

## 4. NAP conflicts — fix before any outreach

Four different versions of this business's contact details are in circulation:

| Field | Repo app (`trafalgar-supermarket`) | Reported by directories / About Us | Conflict |
|---|---|---|---|
| Phone | `0452 480 487` (about-page.tsx) | `(02) 9868 1070` | **Two numbers** |
| Email | `trafalgarsupermarket@gmail.com` | `info@trafalgarsupermarketandcellars.com.au` | **Two addresses** |
| Website | — | `www.trafalgar.net.au` | Points at the non-canonical domain |
| Suburb | Marsfield NSW 2122 | Marsfield; *North Epping* on magicpin | One wrong suburb in the wild |
| Address | `Shop 5, 1 Trafalgar Pl, Marsfield NSW 2122` | `Shop 5/1 Trafalgar Pl` | Formatting only — fine |

Also still live in the codebase, in `client/src/components/admin/content-manager.tsx`: default values of
`123 Main Street, Trafalgar, VIC 3824` and `info@trafalgar-supermarket.com`. These are placeholders from a
template — Trafalgar VIC 3824 is a different town 900 km away in Gippsland. If that ever renders publicly
it will actively confuse Google about where the business is. Worth deleting now.

**Decide and write down one canonical NAP set** before you submit anything anywhere. Every citation built
on the wrong phone number is a cleanup job later.

Verified identifiers for the record: **ABN 62 685 087 110 / ACN 685 087 110**, hours Mon–Sun 9:00–21:00,
trading since 1984 (as *Trafalgar Cellars*, per the site's own About Us), serving Marsfield, Macquarie Park
and Ryde.

---

## 5. Honest read on priorities

For a single-location suburban grocer with a bottle shop, backlinks are **not** the main ranking lever.
Local pack visibility for "supermarket near me" / "bottle shop Marsfield" is driven mostly by Google
Business Profile completeness, proximity, reviews and citation consistency. Links matter for the organic
listings and for overall trust, and 0 referring domains is genuinely a gap worth closing — but in this
order:

1. **Get the site back up** and pick one canonical domain. (Blocker.)
2. **Reconnect Search Console**, and claim/complete Google Business Profile, Apple Business Connect and
   Bing Places. Free, and worth more than any link on the list.
3. **Fix the NAP conflict**, then build the ~15 core AU citations.
4. **Then** work the earned-link plan in `01-link-building-plan.md` — 10–20 genuinely local links over a
   quarter is a realistic, defensible target for this business.

Anyone offering to sell "500 backlinks" or "guaranteed .gov.au links" for this site is selling link-scheme
risk. See `02-gov-edu-backlinks.md` for what a real .gov.au link actually requires.
