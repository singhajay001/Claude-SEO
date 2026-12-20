# Rollback — 2026-12-20

Two production changes exist. Each reverts with a single mutation to an exactly captured prior state.

## R-001 — `/pages/contact`

```graphql
mutation {
  pageUpdate(id: "gid://shopify/Page/133326209270", page: { body: "" }) {
    page { id handle body }
    userErrors { field message }
  }
}
```

Previous value was an empty string, so the revert is exact — there is no partial state to
reconstruct. `title`, `handle`, `isPublished` and `templateSuffix` were never sent and are
therefore already unchanged.

**Verify the revert:**
```bash
curl -s https://www.spirithaus.com.au/pages/contact | grep -c 'LIQP700301260'
# 1 before revert (the sitewide footer notice only) — the body's copy disappears,
# so compare rendered word count instead: 317 words before revert, ~10 after.
```

## R-006 — `/pages/returns`

```graphql
mutation {
  pageUpdate(id: "gid://shopify/Page/133808652534", page: { body: "<PREVIOUS BODY>" }) {
    page { id handle }
    userErrors { field message }
  }
}
```

Substitute `<PREVIOUS BODY>` with the `pages_returns_before.body` string from
`data/policy_bodies_before_2026-12-20.json`, which holds it verbatim. `title`, `handle`,
`isPublished` and `templateSuffix` were never sent and are unchanged.

## Nothing else needs rolling back

| Resource class | Writes made |
|---|---|
| Products (437) | **0** |
| Variants | **0** |
| Collections (41) | **0** |
| Articles (32) | **0** |
| Policies (3) | **0** — `shopPolicyUpdate` denied for lack of `write_legal_policies`; nothing written |
| Pages (29) | **2** (contact body, returns body) |
| Theme files | **0** — access denied |
| Redirects (4) | **0** |
| robots.txt / sitemaps | **0** |
| Navigation / menus | **0** |
| Inventory, prices, taxes, payments, customers | **0** |

## Pre-change snapshots held

| File | Contents |
|---|---|
| `data/raw_crawl_2026-12-20.csv` | Full crawl of 489 URLs: status, title, meta, H1, canonical, robots, JSON-LD types, word and link counts |
| `data/url_inventory.csv` | Same, normalised, with page type and sitemap membership |
| `data/policy_bodies_before_2026-12-20.json` | Verbatim pre-change `body` of the refund policy **and** of `/pages/returns` |
| `data/page_plan.csv` | Per-URL action, rationale, old value, new value, rollback key, status |

The raw HTML of all 489 pages was captured during the crawl but is **not committed** — it is
~85 MB of third-party-rendered markup. Re-run `tools/crawl.py` against
`data/url_inventory.csv` to regenerate.
