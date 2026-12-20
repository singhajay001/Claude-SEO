# Patch — `/policies/refund-policy` (ShopPolicy/44051103990)

**Status: PREPARED, NOT APPLIED.** Requires owner sign-off (see `../OWNER_DECISIONS.md` §1).

## Defects in the live document

| # | Defect | Nature |
|---|---|---|
| 1 | Shopify default boilerplate stacked above the authored policy, contradicting it on return window (30 d vs 14 d), who pays return freight, and refund timing (10/15 vs 5 business days) | **Legal — owner** |
| 2 | `[INSERT RETURN ADDRESS]` unfilled, live | **Legal — owner** |
| 3 | Irrelevant "European Union 14 day cooling off period" (service is NSW-only, no interstate) | **Legal — owner** |
| 4 | Clothing language — "unworn or unused, **with tags**" — on a bottle shop | **Legal — owner** |
| 5 | **Authored block pasted as raw Markdown into an HTML field.** 9 × literal `**bold**`, 7 × literal `##` headings rendering as body text rather than headings, and `[Photo ID on delivery](/pages/photo-id-on-delivery)` rendering as literal text — **a broken, unclickable link** | **Presentational — no term changes** |

Defect 5 alone makes the authored policy read as if written by someone who could not operate
the editor. It is independent of 1–4 and can be applied on its own.

## Option A — recommended: remove boilerplate, convert authored text to HTML

Deletes **only** the Shopify default template block. Every word of the authored SPIRITHAUS
policy is preserved, including its explicit statement that nothing limits Australian Consumer
Law rights. Resolves defects 1–5. No return address is needed because the authored policy
routes returns through email approval first.

Replacement `body`:

```html
<p><strong>SPIRITHAUS PTY LTD</strong>, NSW packaged liquor licence <strong>LIQP700301260</strong>.</p>

<h2>Your rights under Australian Consumer Law</h2>
<p>Nothing on this page limits them. If something arrives <strong>broken, faulty, leaking, wrongly described or not what you ordered</strong>, you are entitled to a replacement or a refund, and we pay the return cost. That is the law, and we would do it anyway.</p>
<p>Tell us within <strong>7 days</strong> at <a href="mailto:sales@spirithaus.com.au">sales@spirithaus.com.au</a> with your order number and a photograph if something is damaged. A photograph usually means we can resolve it without you sending anything back.</p>

<h2>Change of mind</h2>
<p>We accept a change-of-mind return within <strong>14 days</strong>, provided the bottle is <strong>unopened, its seal intact and its label undamaged</strong>, and it has been stored somewhere sensible since it left us. Email us first — do not send anything back before we have replied, because we need to know it is coming.</p>
<p>Return freight on a change of mind is yours. If the bottle arrives back in a condition we cannot resell, we cannot refund it, so pack it as carefully as we did.</p>
<p>This is on top of your rights under Australian Consumer Law, not instead of them. A faulty bottle is not a change of mind and is covered above.</p>

<h2>What we cannot take back</h2>
<ul>
  <li>Anything opened, part-consumed, or with a broken seal — we cannot legally resell it.</li>
  <li>Anything that has been stored badly since it left us.</li>
</ul>

<h2>A bottle that is faulty rather than not to taste</h2>
<p>Wine and spirits are agricultural products and occasionally a bottle is genuinely faulty — corked, oxidised, or otherwise wrong. That is a fault and we will replace it. <strong>Not liking a bottle is not a fault</strong>, and we would rather you told us so we get the recommendation right next time than pretended otherwise.</p>

<h2>Refunds</h2>
<p>Refunds go back to the payment method you used, within <strong>5 business days</strong> of us agreeing to one. Your bank may take a few days more.</p>

<h2>If nobody is home</h2>
<p>Alcohol cannot be left unattended. If our driver cannot hand the order to someone 18 or over who can show photo ID, it comes back to us. See <a href="/pages/photo-id-on-delivery">Photo ID on delivery</a>. We will contact you to arrange redelivery. <strong>The first redelivery is free.</strong> After that a $9.95 redelivery fee applies, because the run has to be paid for twice.</p>
<p>If an order is returned to us and cannot be redelivered, we refund the goods and retain the delivery fee, because the delivery was attempted.</p>

<h2>Cancelling before dispatch</h2>
<p>Email us before your order is dispatched and we will cancel and refund in full. Once it is with the driver we cannot recall it.</p>
```

This is identical in substance to the already-live `/pages/returns`, which is the same authored
policy rendered correctly. **No new term is introduced and no stated right is reduced relative
to the authored policy.** It does remove the boilerplate's 30-day claim — which is the decision
being asked for.

## Option B — presentational only

Keep both blocks exactly as they are, including the contradiction and
`[INSERT RETURN ADDRESS]`, and fix only defect 5. Changes no term whatsoever. Leaves the page
contradictory. Choose this only to buy time.

## Rollback

The current `body` is preserved verbatim in `../data/policy_bodies_before_2026-12-20.json`.
Restore by writing that string back to `ShopPolicy/44051103990`.
