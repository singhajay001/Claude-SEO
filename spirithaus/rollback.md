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

---

## R-007 — Detach 256×256 site icon from 15 product galleries (2026-12-20)

**What changed:** 16 product-media associations removed across 15 products via
`fileUpdate { referencesToRemove }`.

**What did NOT change:** the icon **files themselves were not deleted**. Every one returned
`fileStatus: READY` after the change and remains in Files. No price, SKU, stock, variant,
status, title, description or `featuredMedia` was touched. No variant used an icon as its
image (all 15 products have a single variant with no variant-specific image), so nothing was
cleared from any variant.

**Full pre-change state:** `data/product_media_backup_2026-12-20.json` — every product ID,
`featuredMedia` ID, genuine media IDs, and each icon's media ID, alt text and filename.

**To revert one product**, re-attach its icon file and restore the alt text:

```graphql
mutation Revert {
  fileUpdate(files: [
    { id: "<icon media_id from the backup>",
      referencesToAdd: ["<product_id from the backup>"],
      alt: "<alt from the backup>" }
  ]) { files { id } userErrors { field message code } }
}
```

Position within the gallery is not preserved by re-attaching; the icon sat last on every
product except `jameson-ipa-edition` (positions 2 and 3) and would need reordering with
`productReorderMedia` if exact order mattered. It would not, since the point of the change was
to remove it.

**Reverting is not recommended.** The icon carried bottle-describing alt text — e.g.
*"Talisker Skye Single Malt Whisky, 700mL"* on a 256×256 logo — which is misleading to both
screen-reader users and image search.

---

## R-008 — Revert the two product title corrections

Restores both titles and SEO titles exactly as they were before 2026-12-20. Safe to run
whole or in part; `handle` was never changed, so nothing depends on ordering.

```graphql
mutation {
  a: productUpdate(product: {
    id: "gid://shopify/Product/9512978284790",
    title: "Starward Two-Fold Double Grain Whisky",
    seo: { title: "Starward Two-Fold Double Grain Whisky 700ml | SPIRITHAUS" }
  }) { product { id title } userErrors { field message } }
  b: productUpdate(product: {
    id: "gid://shopify/Product/9512978874614",
    title: "Espolón Tequila Reposado",
    seo: { title: "Espolón Tequila Reposado 700ml | Los Altos | SPIRITHAUS" }
  }) { product { id title } userErrors { field message } }
}
```

Note `b` restores the **acute** accent (Espol**ó**n), which is what was live before.

---

## R-010 — Revert the reclassification

Restores both tag sets exactly. Collections recalculate automatically within ~1 minute.

```graphql
mutation {
  cc: productUpdate(product: {
    id: "gid://shopify/Product/10428853256438",
    tags: ["ready-to-drink", "whisky"]
  }) { product { id tags } userErrors { field message } }
  sd: productUpdate(product: {
    id: "gid://shopify/Product/10320748839158",
    tags: ["flavoured", "liqueurs", "new", "shots", "spirits", "whisky"]
  }) { product { id tags } userErrors { field message } }
}
```

## R-011 — Revert the Espolòn alt text

```graphql
mutation {
  fileUpdate(files: [{ id: "gid://shopify/MediaImage/38980567630070",
                       alt: "Espolón Tequila Reposado, 700mL" }])
  { files { ... on MediaImage { id alt } } userErrors { field message } }
}
```

---

## R-012 — Restore the Chivas Regal 12 duplicate

Run in this order. Nothing was deleted, so this is a full restore.

```graphql
# 1. Republish the retired record
mutation { productUpdate(product: {
  id: "gid://shopify/Product/10320668623094",
  status: ACTIVE,
  tags: ["blended", "duplicate-do-not-publish", "gifting", "spirits", "whisky"]
}) { product { id status } userErrors { field message } } }

# 2. Revert the survivor's consolidation
mutation { productUpdate(product: {
  id: "gid://shopify/Product/9512977694966",
  tags: ["scotch", "spirits", "whisky"],
  seo: { title: "Chivas Regal 12 Year Old 700ml | Speyside | SPIRITHAUS", description: "" }
}) { product { id tags } userErrors { field message } } }

# 3. Revert the barcode to 12-digit UPC-A (drops gtin13 again — intended by this revert)
mutation { productVariantsBulkUpdate(
  productId: "gid://shopify/Product/9512977694966",
  variants: [{ id: "gid://shopify/ProductVariant/51572062879990",
               barcodes: [{ value: "080432402931" }] }]
) { productVariants { id barcodes(first: 2) { nodes { value } } } userErrors { field message } } }
```

Then delete the redirect in **admin → Content → URL Redirects**, or:
`urlRedirectDelete(id: "gid://shopify/UrlRedirect/625914314998")`

---

## R-013 — Restore the `duplicate-do-not-publish` tag

Only tags changed, so these two calls restore the exact prior state.

```graphql
mutation {
  jb: tagsAdd(id: "gid://shopify/Product/10320666296566",
              tags: ["duplicate-do-not-publish"]) {
    node { ... on Product { handle tags } } userErrors { field message } }
  jd: tagsAdd(id: "gid://shopify/Product/10320668459254",
              tags: ["duplicate-do-not-publish"]) {
    node { ... on Product { handle tags } } userErrors { field message } }
}
```

To also undo the Bourbon & Tennessee membership fix (removes the 1L from that collection
again, leaving it inconsistent with its own 700ml sibling):

```graphql
mutation { tagsRemove(id: "gid://shopify/Product/10320668459254", tags: ["bourbon"]) {
  node { ... on Product { handle tags } } userErrors { field message } } }
```

Smart-collection membership reindexes asynchronously — allow about two minutes before
re-reading the collection, as observed when the tag was added.

---

## R-014 — Remove the five dead-URL redirects

Nothing else was changed, so deleting the redirects restores the prior state exactly (the five
URLs return to **404**).

```graphql
mutation {
  a: urlRedirectDelete(id: "gid://shopify/UrlRedirect/625917395190") { deletedUrlRedirectId userErrors { field message } }
  b: urlRedirectDelete(id: "gid://shopify/UrlRedirect/625917427958") { deletedUrlRedirectId userErrors { field message } }
  c: urlRedirectDelete(id: "gid://shopify/UrlRedirect/625917460726") { deletedUrlRedirectId userErrors { field message } }
  d: urlRedirectDelete(id: "gid://shopify/UrlRedirect/625917493494") { deletedUrlRedirectId userErrors { field message } }
  e: urlRedirectDelete(id: "gid://shopify/UrlRedirect/625917526262") { deletedUrlRedirectId userErrors { field message } }
}
```

Or in admin → Content → URL Redirects.

---

## R-015 — Revert the four barcodes to 12-digit UPC-A

Reverting drops `gtin13` from these four product pages again, which is what the revert means.

```graphql
mutation {
  a: productVariantsBulkUpdate(productId: "gid://shopify/Product/9512978612470",
      variants: [{ id: "gid://shopify/ProductVariant/51572064092406", barcodes: [{ value: "721733000739" }] }]) {
    productVariants { id barcodes(first: 2) { nodes { value } } } userErrors { field message } }
  b: productVariantsBulkUpdate(productId: "gid://shopify/Product/9512978940150",
      variants: [{ id: "gid://shopify/ProductVariant/51572064911606", barcodes: [{ value: "721733000715" }] }]) {
    productVariants { id barcodes(first: 2) { nodes { value } } } userErrors { field message } }
  c: productVariantsBulkUpdate(productId: "gid://shopify/Product/9516364693750",
      variants: [{ id: "gid://shopify/ProductVariant/51585274839286", barcodes: [{ value: "080686934035" }] }]) {
    productVariants { id barcodes(first: 2) { nodes { value } } } userErrors { field message } }
  d: productVariantsBulkUpdate(productId: "gid://shopify/Product/9516453363958",
      variants: [{ id: "gid://shopify/ProductVariant/51585712423158", barcodes: [{ value: "088110158606" }] }]) {
    productVariants { id barcodes(first: 2) { nodes { value } } } userErrors { field message } }
}
```
