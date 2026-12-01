# Raw measurements — 2026-12-01

Kept so the next review can diff against a real baseline rather than a remembered one.

## Backlink profile
```
Tool:   OpenRush inspect_backlinks
Target: trafalgarsupermarket.com.au
Views:  authority, referring_domains, anchors, backlinks
As of:  2026-12-01T12:25:27Z

authority:          null
referring_domains:  []        (0 rows)
anchors:            []        (0 rows)
backlinks:          []        (0 rows)
coverage:           returned 0, total_available 0, truncated false
```

```
Tool:   Ahrefs public-domain-rating-free
As of:  2026-12-01

trafalgarsupermarket.com.au   DR  0.0
trafalgar.net.au              DR  0.8
```

```
Tool:   Ahrefs site-explorer-backlinks-stats
Result: HTTP 400 {"error": "Insufficient plan"}
Plan:   Free, billed monthly (units_limit_api_key 200000, usage 0)
Note:   All Site Explorer endpoints unavailable on this key. Public DR endpoint only.
```

```
Tool:   search-console MCP sites_list
google: ERROR service account key file no longer exists at
        /root/.config/search-console-mcp/service-account.json
bing:   ERROR no Bing accounts found
```

## Availability
```
2026-12-01 12:25-12:28Z, 6 requests
https://trafalgarsupermarket.com.au/      HTTP 502 (x6, ~1.6s each)
https://www.trafalgarsupermarket.com.au/  HTTP 302 -> apex -> 502
http://trafalgarsupermarket.com.au/       HTTP 302 -> https -> 502

DNS:
103.29.64.238  trafalgarsupermarket.com.au
103.29.64.238  trafalgar-grocery.custom-ssl.myfoodlink.com  www.trafalgarsupermarket.com.au
```

## Domain Ratings of candidate targets (Ahrefs public DR API, 2026-12-01)

### Government / education
| Domain | DR |
|---|---|
| nsw.gov.au | 92 |
| service.nsw.gov.au | 92 |
| ryde.nsw.gov.au | 92 |
| schools.nsw.gov.au | 92 |
| kentroad-p.schools.nsw.gov.au | 92 |
| data.nsw.gov.au | 92 |
| verify.licence.nsw.gov.au | 92 |
| liquorandgaming.nsw.gov.au | 92 |
| business.gov.au | 90 |
| abr.business.gov.au | 90 |
| mq.edu.au | 84 |
| students.mq.edu.au | 84 |
| sport.mq.edu.au | 84 |
| campuslife.mq.edu.au | 84 |
| tafensw.edu.au | 75 |

### Directories / platforms
| Domain | DR |
|---|---|
| facebook.com | 100 |
| apple.com | 97 |
| bing.com | 93 |
| localsearch.com.au | 85 |
| yellowpages.com.au | 83 |
| truelocal.com.au | 78 |
| yelp.com.au | 75 |
| hotfrog.com.au | 72 |
| mycommunitydirectory.com.au | 65 |
| startlocal.com.au | 59 |
| aussieweb.com.au | 56 |
| cylex.com.au | 29 |
| ryde.city | 0.0 |
| nationalbusinessdirectory.com.au | 0.0 |
| australianbusinessdirectory.com.au | 1.7 |

### Existing scraped listings
| Domain | DR |
|---|---|
| localitybiz.com | 37 |
| firmania.biz | 36 |
| magicpin.com | 34 |
| aussie-hours.com | 33 |
| cumaps.net | 20 |
| aus-places.com | 0.3 |
| whereretail.com | 0.0 |

### Local / community / trade
| Domain | DR |
|---|---|
| timeout.com | 90 |
| tripadvisor.com.au | 87 |
| broadsheet.com.au | 80 |
| bigw.com.au | 77 |
| foodbank.org.au | 76 |
| ozharvest.org | 75 |
| concreteplayground.com | 74 |
| iga.com.au | 73 |
| weekendnotes.com | 73 |
| returnandearn.org.au | 63 |
| myfoodlink.com | 58 |
| beanhunter.com | 43 |
| rydedistrictmums.com.au | 28 |
| macquarieparkrydechamber.com.au | 25 |
| westrydechamber.com.au | 15 |
| spirithaus.com.au | 0.0 |
| trafalgarchamber.com.au | 0.0 |
| macquariepark.org.au | 0.0 |
| sydneynorthbusiness.com.au | 0.0 |

## Verification limits in this session
The sandbox network policy blocked direct page fetches for every host except
`trafalgarsupermarket.com.au`. `www.ryde.nsw.gov.au` and `myfoodlink.com` both failed
(DNS / proxy 403). So page-level details for the council and Foodlink targets come from
search-result summaries, not from reading the pages — flagged inline wherever that matters.
Contact details for Kent Road Public School and the Macquarie University sponsorship pages
came from search results sourced to those institutions' own domains.
