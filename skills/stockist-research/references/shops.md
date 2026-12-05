# The shop sheet

In a connected Google Sheet, use one tab called `Shops` with these columns. In the folder, `stockists/shops.csv` starts with this header line:

```csv
shop,town,kind,website,buyer,contact_route,score,status,why,approach,checked_on,pitched_on,last_contact,reply,notes
```

| Column | Holds |
|---|---|
| `shop` | The shop's name, as they write it. |
| `town` | Town or city, and country if the search crosses borders. |
| `kind` | Gift shop, concept store, gallery, museum shop, garden centre, online boutique, wholesaler… |
| `website` | The shop's own site. |
| `buyer` | The buyer or owner's name, only if they publish it. Otherwise empty. |
| `contact_route` | How they take pitches: the published email, "form on site", "trade fairs only", "Instagram DMs" (as they say). |
| `score` | Out of 10, from the scale below. |
| `status` | One of the statuses below. |
| `why` | One specific line: why they suit, or why they were set aside. |
| `approach` | Anything about how to pitch them: "asks for a line sheet as PDF", "buys in January and July". |
| `checked_on`, `pitched_on`, `last_contact` | Dates, YYYY-MM-DD. |
| `reply` | The gist of their latest reply, in a line. |
| `notes` | Anything else worth keeping. |

## Statuses

`considered` → `shortlisted` → `pitched` → `followed up` → `interested` / `samples sent` / `ordered` / `not now` / `no` / `no reply`.
`set aside` for shops that aren't a fit, with the reason in `why`.

Never delete a row. A shop set aside stays, so it isn't checked again.

## Scoring a shop

Score out of 10, using only what you found. Write a line of evidence for each.

| | Up to | Ask |
|---|---|---|
| **Fit** | 4 | Do they carry independent makers like this one, in this kind of product? |
| **Price** | 3 | Do their price points match this range's retail prices? |
| **Open door** | 2 | Do they take pitches from new makers, by a route the person can use? |
| **Place** | 1 | Are they in a region the brief wants, and clear of any exclusivity? |

| Score | What next |
|---|---|
| 8–10 | Shortlist, and pitch first. |
| 6–7 | Shortlist. |
| 4–5 | Keep as `considered`, with what would change the score. |
| 0–3 | Set aside, with the reason. |

These set a shop aside whatever the score: on the "where not to be" list; already a stockist or pitched before; closing down; "no submissions"; a chain that buys only centrally (note it as a lead for later instead).
