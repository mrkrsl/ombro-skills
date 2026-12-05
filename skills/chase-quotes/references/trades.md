# The trades list

`renovation/trades.csv` starts with this header line:

```csv
trade,part,website,contact_route,checks,checked_on,status,asked_on,chases,last_contact,quote,notes
```

| Column | Holds |
|---|---|
| `trade` | The business name, as they write it. |
| `part` | Which part of the job: "plumbing", "tiling", "whole bathroom". |
| `website` | Their own site. |
| `contact_route` | Their published business email, or "form on site", "phone only". |
| `checks` | What you checked, briefly: "Gas Safe reg. found; 4.8 from 62 reviews; does bathrooms". |
| `checked_on`, `asked_on`, `last_contact` | Dates, YYYY-MM-DD. |
| `status` | One of the statuses below. |
| `chases` | How many chases sent: 0, 1 or 2. |
| `quote` | The quoted price as stated, with VAT noted: "£6,850 + VAT". |
| `notes` | Anything worth keeping: "can't start until March", "recommended by neighbour". |

Statuses: `considered` → `shortlisted` → `asked` → `chased` → `visit booked` → `quoted` → `chosen` / `not chosen`. Also `set aside` (with the reason in `notes`), `declined` (they said no) and `no reply`.

Never delete a row.

## Checking a trade

Note each check and the date. Use only what's public.

- **The work**: their site or reviews show this kind of job.
- **The area**: they say they cover it.
- **Reviews**: recent ones (the last year), on more than one site if you can. Read a few of the worst: are they about price, mess, lateness or quality, and did the trade reply well?
- **Registrations**, where the work needs them and the register is public. In the UK, for example: Gas Safe for any gas work; a competent person scheme (such as NICEIC or NAPIT) for electrics; FENSA or CERTASS for replacement windows. Search the register itself, not the trade's logo.
- **Trading**: a real business address or company number where shown, and signs they're active.

Never contact a trade's past customers, and never look up personal details about the trade.

# The project list

`renovation/project.csv` starts with this header line:

```csv
date,what,trade,kind,amount,status,waiting_on,calendar,source
```

`kind` is `start`, `stage`, `delivery`, `inspection`, `payment`, `finish` or `paperwork`. `amount` as the quote states it, with VAT noted. `status` is `to come`, `done`, `moved` or `paid` (from what the person tells you or a receipt). `waiting_on` names who must finish first. `source` is the quote or email it came from. Never delete a row; when a date moves, mark the old row `moved` and add a new one.
