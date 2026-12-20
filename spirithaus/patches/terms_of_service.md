# Patch — `/policies/terms-of-service` (ShopPolicy/44051136758)

**Status: PREPARED, NOT APPLIED.** Legal document — owner sign-off required.

## Live defects, verified 2026-12-20

This is the **more serious of the two policy problems** and was not in the original brief.

1. **An internal instruction to the merchant is published to customers.** Section 9 contains,
   visibly on the live page:
   > `[NOTE TO MERCHANT: This section accurately characterizes Shopify's relationship with your store and should not be removed or modified.]`

2. **Section 25 "CONTACT INFORMATION" is entirely unfilled** — five live placeholders:
   `[INSERT TRADING NAME]`, `[INSERT BUSINESS ADDRESS]`, `[INSERT BUSINESS PHONE NUMBER]`,
   `[INSERT BUSINESS REGISTRATION NUMBER]`, `[INSERT VAT NUMBER]`.

3. **Four `[LINK]` placeholders** where the Privacy Policy and Refund Policy should be linked
   (intro, §3, §10 ×2). Customers are told to read policies via links that do not exist.

4. **Wrong jurisdiction.** Section 6 asserts protection under *"U.S. and foreign patent,
   copyright and other intellectual property laws"*. Section 25 asks for a **VAT number** —
   not an Australian concept; the business has an **ABN (97 701 853 483)** and charges **GST**.
   Section 22 sets governing law as wherever SPIRITHAUS *"is headquartered"* without naming NSW.

5. **No alcohol-specific terms.** This generic template says nothing about the 18+ requirement,
   photo ID on delivery, licensed supply, or the NSW-only service area — all of which *are*
   properly covered in the authored `/pages/terms`.

## What can be filled from verified, owner-published facts

| Placeholder | Verified value | Source |
|---|---|---|
| `[INSERT TRADING NAME]` | SPIRITHAUS (SPIRITHAUS PTY LTD) | `/pages/terms`, `/pages/delivery` |
| `[INSERT BUSINESS REGISTRATION NUMBER]` | ABN 97 701 853 483 (ACN 701 853 483) | `/pages/terms` |
| `[LINK]` → Privacy Policy | `/policies/privacy-policy` | live |
| `[LINK]` → Refund Policy | `/policies/refund-policy` | live |
| `[INSERT VAT NUMBER]` | **Remove the line** — not applicable in Australia | — |
| `[INSERT BUSINESS ADDRESS]` | **UNRESOLVED** — Marsfield licensed premises or Box Hill admin address? | owner |
| `[INSERT BUSINESS PHONE NUMBER]` | **UNRESOLVED** — no phone is published anywhere on the site | owner |
| `[NOTE TO MERCHANT: …]` | **Delete the bracketed note, keep the section text** | Shopify's own instruction |

## Recommended

1. Delete the `[NOTE TO MERCHANT: …]` bracket immediately — it is an editorial leak, not a term.
2. Resolve which document governs: the authored `/pages/terms` or this generic
   `/policies/terms-of-service`. Checkout links to this one. Having both live with
   **0.000** word overlap is the underlying problem.
3. Fill the four `[LINK]`s and the registration number; remove the VAT line.
4. Decide the published business address and phone, or remove those lines.
5. Have the IP and governing-law sections reviewed for Australian law. **Not legal advice.**
