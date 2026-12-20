# Owner decisions required

Ordered by severity. Each states the evidence, the options, and the exact change that would be applied.

> **Updated 2026-12-20, later the same day.** The owner supplied a replacement Returns & Refunds
> policy. It is **live at `/pages/returns`**. §1 and §3 below are therefore **RESOLVED**, and §2
> is **PARTLY RESOLVED** — one paste into Shopify admin is still required. See §1.

---

## 1. ~~P0 — contradictory refund policy~~ — **RESOLVED, one manual step outstanding**

**What the owner supplied.** A new Returns & Refunds policy, drafted around Australian Consumer
Law, which resolves every defect found:

| Defect | Resolved how |
|---|---|
| 30-day vs 14-day contradiction | Single window: **14 calendar days** from delivery |
| `[INSERT RETURN ADDRESS]` live | **No address published at all** — "contact us for the correct return address … before sending a product back". The correct fix, not a filled-in placeholder. |
| EU 14-day cooling-off on a NSW-only retailer | Removed |
| "unworn or unused, with tags" | Removed |
| Store-paid label vs customer-paid freight | Single statement: customer pays change-of-mind freight; SPIRITHAUS pays where ACL requires |
| 10/15 vs 5 business days | Single statement: **five business days** from approval |
| Raw Markdown rendering (§3) | Rendered as proper HTML — 9 sections, working links |

**Deployed.** `/pages/returns` — live and verified: 612 words, 1 × H1, 9 × H2, zero placeholders,
zero literal Markdown, zero contradictions.

**STILL OUTSTANDING — the owner must paste it once.** `/policies/refund-policy` is a Shopify
*policy* record, not a page. `shopPolicyUpdate` was attempted and **denied**:

> `Access denied for shopPolicyUpdate field. Required access: write_legal_policies access scope.`

Nothing was written to the policy, so **`/policies/refund-policy` still carries the old
contradictory text** and is the version linked from **checkout** and the footer policy strip.

**Do this:** open [Settings → Policies](https://admin.shopify.com/store/1312wd-hk/settings/legal),
switch the Refund policy editor to HTML view (`<>`), and paste
`patches/refund_policy_PASTE_INTO_ADMIN.html` — everything after the comment block. Until that
is done the two documents disagree, which is the original problem in a different place.

### Two deliberate departures from the old published policy — confirm these are intended

Both are lawful and the new text expressly preserves statutory rights, but both **reduce** what
was previously published, so they should not pass unnoticed:

1. **Change-of-mind remedy.** Previously a **refund**; now **exchange or store credit**.
2. **Damage notification window.** Previously **7 days**; now **preferably within 48 hours**.
   (Correctly framed as a recommendation that "does not limit your statutory consumer rights".)

### Two small additions made when rendering it

1. The text names the Delivery and Photo ID on Delivery policies, so those names were
   **hyperlinked** to `/pages/delivery` and `/pages/photo-id-on-delivery`.
2. `SPIRITHAUS PTY LTD` was extended to `SPIRITHAUS PTY LTD, NSW packaged liquor licence
   LIQP700301260.` — matching the previous version of this page and every other page on the
   site. **Say the word and it reverts to your text exactly.**

### Nothing was lost

The old page carried the **$9.95 redelivery fee** and the "refund the goods, retain the delivery
fee" term. The new policy defers these to the Delivery and Photo ID policies — and
`/pages/photo-id-on-delivery` already states both in full, verified. No published term disappeared.

---

## 2. **P0 — `/policies/terms-of-service` is publishing unfilled placeholders and an internal note**


**Not in the original brief. This is the more serious of the two policy defects.**

Verified live on 2026-12-20:

1. **An internal instruction to the merchant is visible to customers.** Section 9 renders, on the page:
   > `[NOTE TO MERCHANT: This section accurately characterizes Shopify's relationship with your store and should not be removed or modified.]`
2. **Section 25 "Contact information" is entirely unfilled** — `[INSERT TRADING NAME]`,
   `[INSERT BUSINESS ADDRESS]`, `[INSERT BUSINESS PHONE NUMBER]`,
   `[INSERT BUSINESS REGISTRATION NUMBER]`, `[INSERT VAT NUMBER]`.
3. **Four `[LINK]` placeholders** where the Privacy and Refund policies should be linked.
   Customers are told to review policies through links that were never inserted.
4. **Wrong jurisdiction.** Section 6 claims protection under *"U.S. and foreign patent,
   copyright and other intellectual property laws"*; Section 25 asks for a **VAT number**,
   which does not exist in Australia — this business has an **ABN** and charges **GST**;
   Section 22 sets governing law as wherever SPIRITHAUS *"is headquartered"*, unnamed.
5. **Nothing alcohol-specific** — no 18+ requirement, photo ID, licensed supply or NSW-only
   service area, all of which *are* properly covered in the authored `/pages/terms`.

Delete the `[NOTE TO MERCHANT: …]` bracket at the very least — that is an editorial leak, not
a term, and needs no legal thought. The rest is in `patches/terms_of_service.md`, including
which placeholders can be filled from already-published facts and which need a decision.

**The same access problem applies here.** `shopPolicyUpdate` is denied, so this cannot be fixed
from here either. It must be pasted in
[Settings → Policies](https://admin.shopify.com/store/1312wd-hk/settings/legal).
Guidance in `patches/terms_of_service.md`.

---

## 3. ~~P0 — refund policy pasted as raw Markdown~~ — **RESOLVED**

Fixed by the owner-supplied replacement, rendered as proper HTML. Live at `/pages/returns`:
verified zero literal `**` markers, zero literal `##` headings, and the previously broken
Photo ID link now works. **The same fix reaches `/policies/refund-policy` only once §1's paste
step is done.**

---

## 4. **P1 — 8 in-stock products have no product photograph**

Their only image is the 256×256 site icon, served to Google at `width=1200`. All 8 are
**active and in stock**. This fails Google's product-image requirements (so they are
ineligible for product rich results and Shopping), and it suppresses conversion on
the product page itself.

| Handle | Note |
|---|---|
| `patron-silver` | $85.99, flagship tequila — *Patrón Añejo beside it has a real photo* |
| `patron-xo-cafe` | |
| `amrut-fusion` | |
| `espolon-tequila-reposado` | |
| `monkey-shoulder` | |
| `rampur-double-cask` | |
| `starward-two-fold` | |
| `tequila-blu` | |

**Needed from owner:** genuine photography or brand-supplied assets the business is
licensed to use. A generated or substituted bottle image presented as a product photograph
is prohibited and was not produced.

---

## 5. **P1 — Theme connector permission (blocks the remaining technical work)**

`theme_bash` returns *"This connector requires additional permissions. The user needs to
reconnect it from connector settings with the appropriate access."*

Blocked by this, with findings already diagnosed and ready to apply:

- **Homepage mobile LCP 3.9 s** (performance 78 vs 92–96 elsewhere) — hero priority, ~90 ms render-blocking, ~59 KiB unused JS.
- **Colour contrast 1.01:1** — effectively invisible text (`#111110` on `#131312`) on the footer newsletter label and a button span. Needs 4.5:1.
- **Invalid heading order** on collection pages — product cards emit `<h3>` with no intervening `<h2>`.
- **Organization and LiquorStore JSON-LD are two disconnected entities** for the same business — no shared `@id`, so `sameAs` and the licence identifier never attach to the same node.
- **`/collections/all`** has no meta description and a 22-character title; it is a generated route, not a Collection record, so it is theme-only.

---

## 6. **P1 — `/collections/specials` is empty but live and indexable**

0 products, published to the online store, present in the sitemap. It is a rule-driven smart
collection built from live prices, so it will repopulate when something is reduced.
Unpublishing it removes a thin page from the index but risks it staying hidden later.
**Owner's call**; not actioned.

---

## 7. **P2 — Which Terms and which Privacy document governs?**

| Authored (linked in footer "Delivery and help") | Shopify default (linked in footer policy strip) |
|---|---|
| `/pages/terms` — "Terms of sale", 599 w, names ABN/ACN/licence | `/policies/terms-of-service` — 3,796 w generic |
| `/pages/privacy` — 782 w | `/policies/privacy-policy` — 2,374 w generic |

8-gram overlap is **0.000** and **0.001** — these are genuinely different documents, not
duplicates. Both sets are reachable from the footer. **Which governs a dispute?** A legal
question, not an SEO one. Checkout links to the `/policies/` versions.

---

## 8. **P2 — No phone number is published anywhere on the site**

Confirmed by regex sweep across all 486 live pages: email (`sales@spirithaus.com.au`), ABN
and licence appear; **no phone number does**. Two candidates exist but neither was published:
`0452480487` (Shopify shop record) and `(02) 9868 1070` (third-party directory listing for
the Marsfield premises). Neither was added to the contact page or to structured data.
**Confirm which, if either, is the customer line.**

---

## 9. **P2 — 250 of 377 products carry no GTIN or MPN**

Recommended by Google, not required. **Not invented.** Supplying real barcodes would improve
product rich-result and Shopping eligibility.

---

## 10. **P2 — 15 products carry the site icon as a junk gallery image**

`featuredMedia` is correct on all 15, so the primary image is fine. But a 256×256 icon sits
in the gallery carrying bottle-describing alt text (e.g. *"Talisker Skye Single Malt Whisky,
700mL"* on an icon). Deleting media across 15 records is a multi-record destructive write, so
it is **proposed, not applied**. Say the word and it is one batch.
