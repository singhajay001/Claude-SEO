# Canonical NAP — DECIDE AND FILL IN

One source of truth for every citation, directory and schema block. **Nothing is submitted anywhere until
the owner confirms the rows marked ⚠.**

| Field | Value | Status |
|---|---|---|
| Legal / registered name | *(as registered under ABN 62 685 087 110)* | ⚠ confirm |
| Trading name | Trafalgar Supermarket & Cellars | confirmed (site, directories) |
| Address | Shop 5/1 Trafalgar Pl, Marsfield NSW 2122 | confirmed |
| Phone | ⚠ **`(02) 9868 1070`** (directories, About Us) **or `0452 480 487`** (repo app)? | ⚠ conflict — pick one |
| Email | ⚠ **`info@trafalgarsupermarketandcellars.com.au`** or `trafalgarsupermarket@gmail.com`? | ⚠ conflict — pick one |
| Canonical website | ⚠ `https://trafalgarsupermarket.com.au` (recommended) — 301 `trafalgar.net.au` to it | ⚠ decide |
| Hours | Mon–Sun 9:00–21:00 | confirm still current |
| ABN / ACN | 62 685 087 110 / 685 087 110 | confirmed (site) |
| Trading since | 1984 (opened as Trafalgar Cellars) | confirmed (site About Us) |
| Primary categories | Supermarket; Grocery store; Liquor store | — |
| Service area | Marsfield, Macquarie Park, North Ryde, East Ryde, Epping | confirm delivery radius |

## Known bad data in circulation — fix after deciding the above
- `magicpin.com` lists the store in **North Epping** (wrong suburb).
- `client/src/components/admin/content-manager.tsx` defaults to **`123 Main Street, Trafalgar, VIC 3824`**
  and **`info@trafalgar-supermarket.com`** — template placeholders for a different town in Victoria.
  Delete.
- About Us points customers at `www.trafalgar.net.au`, not the Foodlink store domain.
