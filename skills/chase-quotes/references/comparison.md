# Reading a quote

Save each quote to `renovation/quotes/<trade>.md` under the same headings. Quote the trade's own words where it matters. Write "not stated" where they don't say.

```markdown
# K. Davies Plumbing & Heating: bathroom, quoted 2 Dec

**Price:** £6,850 + VAT
**Includes:** strip out, plumbing, fitting suite, towel rail, extractor, plastering.
**Excludes:** tiling, waste removal, decorating.
**Materials:** we supply the suite and tiles; they supply pipework and fittings.
**Payment:** 30% deposit, 40% at first fix, 30% on completion.
**Start / duration:** from 19 January, about three weeks.
**Guarantee:** 12 months on workmanship.
**Price holds for:** 30 days.
**Certificates:** electrical certificate via their electrician.
**Catches:** "Subject to inspection under the floor."
```

# The comparison

`renovation/comparison.md`: one table per part, from the script's output. Totals only from code.

```markdown
| | K. Davies | Ashworth & Son | Northside Plumbing |
|---|---|---|---|
| Quoted | £6,850 + VAT | £7,900 + VAT | awaiting |
| Tiling | not included: £950 + VAT (Ashworth's itemised price) | included (£950 itemised) | |
| Waste removal | not included: £280 + VAT (Ashworth's itemised price) | included (£280 itemised) | |
| Decorating | ceiling not included | ceiling only | |
| **Total for the job as briefed, inc. VAT** | **£9,696** (6,850 + 950 + 280, + 20% VAT) | **£9,480** (7,900 + 20% VAT) | |
| Deposit | 30% | 20% | |
| Start | 19 Jan | 12 Jan | |
| Guarantee | 12 months | 24 months | |
| Catches | subject to inspection under floor | none stated | |

Workings: renovation/scripts/compare.py, run 5 Dec.
```

Notes:

- **The total for the job as briefed**: each quote's price plus the cost of what it leaves out, so the totals cover the same work. Price a missing item only from another quote's itemised figure or the trade's own optional extra, and say which. If nothing prices it, write "plus tiling, not priced" and don't total.
- **VAT** shown the same way for every quote. If a trade isn't VAT registered, say so.
- **Catches** in the trade's words.

Under the table:

```markdown
## Questions worth asking
- K. Davies: what might the inspection under the floor find, and what would it cost?
- Ashworth & Son: is the 24-month guarantee on materials and labour?

## My reading
Ashworth & Son is the most complete, can start on your date and comes out £216 cheaper for the whole job once tiling and waste are added to K. Davies's price. K. Davies also leaves the ceiling undecorated. Your call.
```
