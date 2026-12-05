# Sorting customer email

| Kind | Looks like | What next |
|---|---|---|
| `order` | Where's my order, has it shipped, tracking says… | Look up the order and tracking; draft the answer. |
| `return` | Can I return or exchange, it doesn't fit | Check the order date against the policy; draft the how-to, or set aside if it's outside the policy. |
| `product` | Does it come in green, what size, is it dishwasher safe | Answer from the product page and the owner's notes; if they don't say, set aside rather than guess. |
| `change` | New address, cancel, add to my order | Check it hasn't shipped; draft the reply; set aside the change itself for the owner to make. |
| `complaint` | Broken, late, wrong item, unhappy | Set aside, with the order and a suggested reply. |
| `refund` | Asks for money back, or a refund is the right answer | Set aside over the limit; under it, draft only if the policy or a decision covers it. |
| `wholesale` | Shops and stockists asking about trade | File for the owner with a one-line summary. |
| `press` | Journalists, bloggers, influencers, collaborations | File for the owner with a one-line summary. |
| `spam` | Sales pitches, SEO offers, scams | Count them. Never reply. |
| `other` | Anything else | Set aside if it needs an answer. |

When an email is two kinds (a late parcel and a complaint), use the one that needs more care.

# The log

`customer-inbox/log.csv` starts with this header line:

```csv
received,customer,kind,order,summary,action,status,replied_on,notes
```

| Column | Holds |
|---|---|
| `received` | Date and time, YYYY-MM-DD HH:MM. |
| `customer` | Their name as they sign it. Not their address. |
| `kind` | From the table above. |
| `order` | The order number, if there is one. |
| `summary` | What they asked, in one line. |
| `action` | `drafted`, `set aside`, `filed`, `sent under brief`, `no reply needed`. |
| `status` | `waiting for approval`, `sent`, `waiting on customer`, `waiting on owner`, `done`. |
| `replied_on` | Date the reply was sent. |
| `notes` | Anything worth keeping: "courier queried", "follows decision of 3 Dec". |

Never delete a row. Update `status` and `replied_on` as things move.
