# The market log

In a CRM, log each entry as a note or activity on the competitor's (or customer's) company record. In the folder, `market-watch/log.csv` starts with this header line:

```csv
date,company,kind,what,evidence,why_it_matters
```

| Column | Holds |
|---|---|
| `date` | When it was noticed, YYYY-MM-DD. |
| `company` | The competitor, customer or prospect, as they write their name. |
| `kind` | One of the kinds below. |
| `what` | What changed or was said, in one line. |
| `evidence` | The page or post's address, and the old value where there was one. |
| `why_it_matters` | One line, or empty. |

## Kinds

| Kind | Means |
|---|---|
| `price` | A price, plan or discount changed. |
| `product` | A feature, launch, integration or removal. |
| `company` | Funding, a hire, a partnership, a customer won, an acquisition. |
| `message` | A change in how they describe themselves: headline, positioning, claims. |
| `mention` | A social conversation about this business worth keeping. |
| `news` | Market news that touches this business. |

Never delete a row. If an entry turns out wrong, add a new row correcting it.
