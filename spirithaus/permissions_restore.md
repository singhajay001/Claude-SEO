# Restoring the two blocked permissions

Two grants are blocking work. Both are made by you in Shopify admin; neither can be
granted from this session. Exact steps follow.

## 1. Legal policy write access — unblocks the two checkout-linked policies

**Blocker.** `shopPolicyUpdate` returns:
`Access denied for shopPolicyUpdate field. Required access: write_legal_policies access scope.`
It was attempted once and refused. **Nothing was written** — there is no half-applied state.

**You do not need to fix this to get the policies live.** Pasting is faster than
re-authorising, and the paste-ready files are already prepared:

1. Open **Shopify admin → Settings → Policies**
   (`https://admin.shopify.com/store/1312wd-hk/settings/legal`)
2. Click into **Refund policy**, switch the editor to HTML/source view (the `<>` button).
3. Select all, delete, paste the whole body of
   `patches/refund_policy_PASTE_INTO_ADMIN.html` **below** its comment block. Save.
4. Repeat for **Terms of service** with `patches/terms_of_service_PASTE_INTO_ADMIN.html`.
5. Verify: `python3 -I tools/verify_policies.py` — expect **19 PASS, exit 0**.

**Do the refund policy first.** The Terms of Service links to `/policies/refund-policy`,
which still serves the old contradictory text until that paste is done.

**If you would rather grant the scope** so it can be done by API in future: this scope
belongs to the app this session connects through. It is granted by reinstalling or
re-authorising that app with `write_legal_policies` included — in **Settings → Apps and
sales channels**, open the app, and accept the updated permission request. A connector
cannot widen its own scopes, so the request has to come from the app side first. Pasting
avoids all of this.

## 2. Theme access — unblocks eight technical and accessibility fixes

**Blocker.** `theme_bash` returns: *"This connector requires additional permissions."* No
theme file has been read or written at any point in this project.

**To restore:** in **Shopify admin → Settings → Apps and sales channels**, open the app
this session connects through and grant theme read/write (`read_themes` / `write_themes`).
As above, the app must request it; the connector cannot widen its own scopes.

**Safety rails that will be used once it is granted**, per your instruction:

- Work on a **duplicate of the live theme**, never the live theme directly. (The tooling
  enforces this: writes targeting the live/MAIN theme are blocked outright.)
- Re-run Lighthouse mobile and the axe checks on the duplicate **before** publishing, and
  compare against the recorded baseline: home 78 / delivery 95 / collection 96 / product
  92 / article 96, SEO 100 and CLS 0 on all five.
- Regression-check titles, H1 counts, canonicals and JSON-LD across the five templates
  after each change.
- **No performance gained by disabling analytics, consent controls or customer-facing
  functionality.** Excluded by instruction and by judgement — and the single largest
  homepage win (LCP 3.9s) is image and font delivery, which needs none of that.

### The eight fixes, in the priority you set

| # | Fix | Detail | Priority |
|---|---|---|---|
| 1 | Homepage LCP | 3.9s; mobile performance 78. Image and font delivery on the hero. | **1 — LCP** |
| 2 | Mobile performance | Same template work as #1; the other four templates are already 92–96. | **2 — mobile** |
| 3 | Footer newsletter contrast | **1.01:1**, `#111110` on `#131312`, on `label.field__label` and `span.cursor-pointer` in `button.group`. Fails WCAG AA badly — effectively invisible text. | **3 — accessibility** |
| 4 | Collection card heading order | `h3.sh-card__name` with no intervening `<h2>`. | **4 — heading hierarchy** |
| 5 | `producer` facet label | Renders lowercase where all seven sibling labels are title case. One word. | 5 |
| 6 | `Organization` JSON-LD has no `@id` | So it never resolves to the `LiquorStore` node. Two disconnected entities. | 5 |
| 7 | `ItemList` on 41 collection pages | Would put SPIRITHAUS ahead of every specialist competitor benchmarked. | 6 |
| 8 | Postcode-to-zone delivery table | Needs the zone data from you as well as the template. | 6 |

Items 1–4 are exactly the order you specified. Item 3 is listed third per your priority,
though on severity alone a 1.01:1 contrast ratio is the worst defect on the site.

**Not promised:** mobile Lighthouse above 90 on the homepage. It is a reasonable target
and worth aiming at, but whether it is reachable depends on what the hero and third-party
scripts turn out to cost, and that cannot be known without reading the theme. The other
four templates already exceed 90.
