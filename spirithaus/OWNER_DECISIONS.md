# Owner decisions required

Ordered by severity. Each states the evidence, the options, and the exact change that would be applied.

---

## 1. **P0 — `/policies/refund-policy` holds two contradictory policies**

**Evidence.** The live policy document contains the unmodified Shopify default returns
template *stacked above* the authored SPIRITHAUS policy. The authored policy alone is
published, cleanly and without contradiction, at `/pages/returns` (451 words). 8-gram
Jaccard similarity between the two documents is **0.501** — i.e. the authored text is
duplicated inside the policy field, under the boilerplate.

**The contradictions, verbatim:**

| Boilerplate block (Shopify default) | Authored SPIRITHAUS block |
|---|---|
| "We have a **30-day** return policy" | "change-of-mind return within **14 days**" |
| "we'll send you a **return shipping label**" | "Return freight on a change of mind is **yours**" |
| "refunded … within **10 business days**" / "more than **15 business days**" | "within **5 business days** of us agreeing to one" |
| "unworn or unused, **with tags**" | (clothing language; this is a bottle shop) |
| "**European Union** 14 day cooling off period" | (SPIRITHAUS delivers **NSW only**, no interstate let alone EU) |
| "Returns will need to be sent to: **`[INSERT RETURN ADDRESS]`**" | "Email us first" — no address needed |
| "we cannot accept returns on **sale items** or gift cards" | (a blanket sale-item exclusion sits awkwardly beside Australian Consumer Law) |

**Why this was not fixed autonomously.** Removing the boilerplate narrows a published
consumer-facing return window from 30 days to 14. That is a material change to legal terms,
which the brief reserves for the owner — even though the evidence strongly indicates the
boilerplate is leftover default text the owner never wrote.

**Recommended:** confirm 14 days is the operative change-of-mind window, then apply
`patches/refund_policy.md` — which deletes *only* the default template block and leaves the
authored policy, including its explicit preservation of Australian Consumer Law rights,
untouched. This removes the unfilled placeholder without anyone guessing an address.

**Do not** simply fill in `[INSERT RETURN ADDRESS]`: the authored policy routes returns
through email approval first, which is the safer process and needs no published address.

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

---

## 3. **P0 — the refund policy's authored text was pasted as raw Markdown**

Independent of §1 and fixable without touching a single term. The authored block renders
literally on the live page: **9** visible `**bold**` marker pairs, **7** `##` lines rendering as
body text instead of headings, and `[Photo ID on delivery](/pages/photo-id-on-delivery)`
rendering as literal text — **a broken, unclickable link** on the one page where a customer
most needs it. `/pages/returns` carries the same policy correctly formatted, so this is a paste
error in the policy field only. `patches/refund_policy.md` Option B fixes only this and changes
no term.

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
