# `/policies/terms-of-service` — exact edit list

**Live state verified:** 2026-12-20, HTTP 200, 3,796 words.
**Why an edit list and not a replacement file:** this is a legal document. Regenerating 3,796
words risks silently altering legal wording. Every change below is a precise find/replace you
or your adviser can review in isolation. **Nothing here has been applied** — `shopPolicyUpdate`
is denied for want of the `write_legal_policies` scope.

Apply in **Settings → Policies → Terms of service**, HTML view:
https://admin.shopify.com/store/1312wd-hk/settings/legal

---

## A. Resolvable from facts already published on your own site

### A1 — Delete the leaked internal note (**do this first**)

Section 9 currently serves an instruction written for you, to your customers.

**Find:**
```
[NOTE TO MERCHANT: This section accurately characterizes Shopify's relationship with your store and should not be removed or modified.]
```
**Replace with:** *(nothing — delete it)*

**Keep Section 9 itself.** The note is right that the section should stay; the note is what
should go. Delete only the bracketed sentence.

### A2 — Trading name

**Find:** `[INSERT TRADING NAME]`
**Replace with:** `SPIRITHAUS PTY LTD, NSW packaged liquor licence LIQP700301260`

Basis: the entity name and licence number you already publish on `/pages/returns`,
`/pages/contact`, `/pages/delivery` and every other page. Matching them keeps the site
consistent. If you would rather the licence number not appear here, use `SPIRITHAUS PTY LTD`
alone — but it is on every other page.

### A3 — Business registration number

**Find:** `[INSERT BUSINESS REGISTRATION NUMBER]`
**Replace with:** `ABN 97 701 853 483`

Basis: published on your own site and verified in the crawl of all 486 pages.

### A4 — Delete the VAT line

**Find:** `[INSERT VAT NUMBER]`
**Replace with:** *(nothing — delete the whole line)*

**Australia has no VAT.** GST registration is identified by the ABN, which A3 already supplies.
**No GST number has been invented** — none is published anywhere for this business, so there is
nothing to cite. Deleting the line is correct; filling it would be wrong.

### A5 — Four `[LINK]` tokens are serving as broken links

All four sit in sentences that promise a link and deliver literal text. Replace each
`[LINK]` with a real anchor, in order of appearance:

| # | Section / context | Replace `[LINK]` with |
|---|---|---|
| 1 | "…these Terms of Service and our Privacy Policy **[LINK]**" | `<a href="/policies/privacy-policy">Privacy Policy</a>` |
| 2 | "…solely in accordance with our Refund Policy **[LINK]**" | `<a href="/policies/refund-policy">Refund Policy</a>` |
| 3 | §10, "…our Privacy Policy, which can be viewed here **[LINK]**" | `<a href="/policies/privacy-policy">here</a>` |
| 4 | §10, "Review our privacy policy **[LINK]**" | `<a href="/policies/privacy-policy">privacy policy</a>` |

Two notes before you paste:

- These point at the `/policies/` records, which is self-consistent for a `/policies/` document.
  **But link #2 is only correct once you have pasted the refund-policy patch** — until then it
  points at the old contradictory text. Do that paste first.
- Which privacy document governs is **still open** (decision 7): you have both
  `/policies/privacy-policy` and `/pages/privacy`, and measurement put them at 0.001 similarity,
  so they are genuinely different documents. If `/pages/privacy` is the one that governs,
  repoint all three privacy links there instead.

### A6 — Intellectual property clause cites the wrong country

**Find:** `protected by U.S. and foreign patent, copyright and other intellectual property laws`
**Replace with:** `protected by Australian and foreign patent, copyright and other intellectual property laws`

Basis: SPIRITHAUS PTY LTD is an Australian company trading only in NSW. This is a factual
correction, not a change of legal position.

---

## B. Cannot be resolved without you — **not invented**

### B1 — `[INSERT BUSINESS ADDRESS]`

**No address is published anywhere on your site.** The public liquor-licence record for
LIQP700301260 names *Trafalgar Cellars of Marsfield, Marsfield NSW 2122*, but that is the
licensed premises of a related business and is **not confirmed as SPIRITHAUS's registered or
business address**.

**It has deliberately not been inserted.** Publishing an unconfirmed address would create
exactly the false-storefront claim the brief forbids. Supply the correct address, or tell me to
delete the line.

### B2 — `[INSERT BUSINESS PHONE NUMBER]`

**No phone number appears on any of the 486 pages crawled.** Nothing to cite, and a number
cannot be invented. Supply one, or delete the line — but see decision 8: a contactable number
is a trust signal a verified competitor publishes and you do not.

### B3 — Section 22, Governing Law — for your adviser, not for me

Currently reads: *"…shall be governed by and construed in accordance with the federal and state
or territorial courts in the jurisdiction where SPIRITHAUS is headquartered."*

Not a placeholder, so it is not broken. But it is vague, and the phrasing "governed by … courts"
is odd — jurisdiction and governing law are normally stated separately. For a NSW-only retailer
naming New South Wales, Australia explicitly would be clearer.

**No wording is proposed.** Governing law is a legal judgement, outside what this project
should decide.

---

## C. Not a defect — do not "fix" this

**`[agent name]`** in Section 14 (AGENTS) is **intentional**. It appears inside a quoted
user-agent string — `"Agent/[agent name]"` — and is Shopify's own template text instructing
automated agents what to substitute. It is addressed to the agent, not to you.

**Leave it exactly as it is.** It was flagged by the automated placeholder sweep and then
cleared on inspection; it is recorded here so nobody else deletes it later.

---

## After pasting

Re-run the verification to confirm the live document is clean:

```bash
python3 -I spirithaus/tools/crawl.py   # or re-check the single URL
```

The assertions that should pass: no `[INSERT`, no `[LINK]`, no `NOTE TO MERCHANT`, no `VAT`,
no `U.S. and foreign`; `[agent name]` **should still be present**.
