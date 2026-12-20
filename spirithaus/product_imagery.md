# Product imagery — the eight products with no photograph

**Status: BLOCKED ON OWNER. Zero images sourced, zero deployed, zero fabricated.**

Owner decision #2 authorised a dedicated imagery workstream to "source high-resolution
authentic images from manufacturers, distributors or other authorised sources", and
required that usage rights be verified. It also said: "Do not fabricate bottle
photography, alter product packaging or use photographs of similar but different
products." And: "If suitable photography cannot be obtained, document the affected
products and source requirements."

That last sentence is what happened. This document is that record.

## The headline

**Usage rights evidenced for 0 of 8 products.**

Not "rights unclear" — rights *absent*. No brand in this set publishes a licence that
permits an independent Australian retailer to reproduce its bottle photography. Finding
a high-resolution image is trivial; every one of these brands has press kits and
thousands of retailer listings. Being **allowed to publish it** is the blocker, and it is
not a blocker an agent can clear. It needs a written grant from each rights holder.

I did not download, stage, optimise or upload any image, because publishing one would
have meant publishing it without permission.

## The eight products

| Handle | Brand owner to request from | Identity established | Rights |
|---|---|---|---|
| `amrut-fusion` | Amrut Distilleries | Yes | REQUEST REQUIRED |
| `espolon-tequila-reposado` | Campari Group | Yes | REQUEST REQUIRED |
| `monkey-shoulder` | William Grant & Sons | Yes — **but see packaging note** | REQUEST REQUIRED |
| `patron-silver` | Bacardi (Patrón Spirits) | Yes — **but see packaging note** | REQUEST REQUIRED |
| `patron-xo-cafe` | Bacardi (Patrón Spirits) | Yes — **but discontinued, see below** | REQUEST REQUIRED |
| `rampur-double-cask` | Radico Khaitan | Yes | REQUEST REQUIRED |
| `starward-two-fold` | Starward Whisky | Yes | REQUEST REQUIRED |
| `tequila-blu` | **Not established** | **No** | NOT AVAILABLE |

### `tequila-blu` is different from the other seven

Its identity could not be established at all. "Tequila Blu" does not resolve to a
confirmed brand, producer, NOM or bottling. Until someone at SPIRITHAUS says what is
actually in the bottle — producer, NOM number, volume, expression — no image can be
sourced for it, because there is nothing to source an image *of*. A plausible-looking
blue-bottled tequila photograph would be a guess presented as a fact.

**This one needs an answer from the owner before anything else can happen.**

## Two packaging traps

Sourcing the first good image for either of these would risk publishing the wrong bottle:

- **`monkey-shoulder`** — William Grant & Sons is mid-rollout on a packaging change.
  Press and retailer images are currently a mix of old and new livery. An image sourced
  today has a real chance of not matching what ships to a customer.
- **`patron-silver`** — new packaging from August 2025. Most images still in circulation,
  including on retailer sites, show the previous bottle.

For both, the image must be requested *with a date*, and the brand asked which livery is
current for the Australian market.

## `patron-xo-cafe` — a commercial question, not an imagery one

Independently verified this one, because it changes what the product page should say.

**Patrón XO Cafe is discontinued globally.** Australian retailers list it explicitly as
such — Cellars Market (1L, "DISCONTINUED / Last Stock!"), Kogan/My Liquor Online (750mL
"(Discontinued)"), Paul's Liquor (700mL, "considered a collectors item as this range has
since been discontinued").

That is not a defect. Selling remaining stock of a discontinued bottle is legitimate and
is often the point. But it is an **owner decision** whether the page should say so —
"discontinued, final stock" is both true and a genuine reason to buy now, and it is the
kind of honest scarcity that does not require inventing anything. I have not added it,
because whether to merchandise it that way is a commercial call.

Bacardi is unlikely to supply fresh photography for a discontinued line. A rights request
for this one should expect "no".

## Three copy claims I checked rather than accepted

The imagery workstream reported three product-data discrepancies. **I verified each
against the producer's own evidence before acting. Two held up and are now fixed. One did
not hold up and was discarded.**

### 1. `starward-two-fold` descriptor — CONFIRMED, FIXED

Was titled "Starward Two-Fold **Double Grain** Whisky".

Starward's own product page calls it **"Wheat & Single Malt Whisky"**, 700mL / 40%, and
its page title reads "Two-Fold Wheat & Single Malt Whisky | Starward AU".

The sharper problem: Starward still uses "Double Grain Whisky" — for **Honeycomb**, a
different bottle in the same range, shown in the recommendation module on that very page.
So "Double Grain" was not retired, it was reassigned. Keeping it on Two-Fold was not just
stale, it pointed at the wrong product.

Corrected to the producer's current descriptor. The existing product description was
already accurate ("two grains — malted barley and Australian wheat, distilled
separately") and was left untouched.

### 2. `espolon-tequila-reposado` brand spelling — CONFIRMED, FIXED

Was "Espol**ó**n" (acute). The brand's own site, espolontequila.com, labels it
"Espol**ò**n" (grave) in its brand module and image alt text. Two of three retailer
sources checked also use the grave accent.

Corrected. Cosmetic, and it does not change how the product is found — nobody types
either accent — but the brand's name is the brand's to spell. Vendor
"Destiladora San Nicolás" was already correct and was left alone.

### 3. `patron-xo-cafe` volume — **NOT CONFIRMED, NO CHANGE MADE**

The claim was that SPIRITHAUS lists 750mL, a US format, where Australian retail is
700mL.

**This is wrong.** All three formats are genuinely sold in Australia: 700mL (Paul's
Liquor), **750mL (My Liquor Online, Kogan)** and 1L (Cellars Market). 750mL is not a
US-only format for this product.

I have no evidence about which bottle SPIRITHAUS actually holds, and guessing at a volume
would be worse than leaving a correct one alone. **Nothing was changed.** If the listing
is wrong, only stock on hand can settle it.

This is why the claims were checked rather than applied.

## What the owner needs to do

Nothing here can proceed without these, in order:

1. **Identify `tequila-blu`.** Producer, NOM, volume, expression. Blocks everything for
   that product.
2. **Decide the source route.** Either:
   - *Request rights from each brand owner.* Free, slow, and the only route that produces
     a licensed image. Seven requests. Ask each for current-livery, high-resolution
     assets for Australian retail use, and for Monkey Shoulder and Patrón Silver ask
     explicitly which packaging is current here.
   - *Photograph the stock yourself.* Costs time, not licence fees. SPIRITHAUS holds the
     bottles. Owner-shot photography is unambiguously yours to publish, needs no
     permission, and sidesteps both packaging traps entirely, because you would be
     photographing the bottle that actually ships. For eight products this is very
     probably the faster route, and it is the one I would take.
3. **Decide on `patron-xo-cafe`** — whether to state "discontinued, final stock" on the
   page.
4. **Confirm the `patron-xo-cafe` bottle volume** from stock on hand.

Until one of those routes is taken, these eight products keep a placeholder gallery. The
site icon has already been detached from their Product JSON-LD image arrays, so they no
longer publish a logo as if it were a bottle — see release R-007. That stops the schema
being wrong. It does not give the pages a photograph.

## What was deliberately not done

- No image sourced, downloaded, optimised, uploaded or attached.
- No AI-generated or substitute bottle photography, for any of the eight.
- No photograph of a similar-but-different product.
- No packaging altered.
- No product unpublished and no inventory status changed — owner decision #2 forbade this
  without approval, and these products remain on sale.
- No rights claim asserted that is not evidenced. Rights evidenced: **0 of 8.**
