# Call prep

One block per call, in the order of the day. Readable in a minute.

```markdown
## 10:00 · Hollis Freight · Dan Okafor, Operations Director

**Stage:** Talking · £18k a year · last contact 2026-11-18 (intro call)

**Last time:** asked about multi-site pricing; worried about switching mid-quarter.
**Since then:** opened a second depot in Wakefield (their news page, 2026-11-25).
**Ask:** how are the two depots sharing schedules today? Who else needs to say yes?
**Watch for:** the switching worry; we have a pilot offer for exactly that.
```

Notes:

- **Since then**: only what's real and new: their news, a hire, a job ad, a change on their site. Say "nothing new found" rather than pad it.
- **Ask**: two questions at most, each pointing at the next step.
- Leave out anything private you only know from another customer.

## The pipeline file

Without a CRM, `sales/pipeline.csv` starts with this header line:

```csv
company,contact,email,source,score,stage,value,last_contact,next_step,notes
```

Stages as agreed in `sales/brief.md`. Dates YYYY-MM-DD. `notes` is one line on the latest; replace it, don't let it grow. Never delete a row: a lost deal stays, with stage `Lost` and the reason.
