# The venue shortlist

```markdown
## Shortlist (4 of 23)

| | The Granary | Millbrook House | … |
|---|---|---|---|
| Where | Hebden Bridge, 8 min from the station | Ilkley, 25 min walk | |
| Takes | 60 seated | 45 seated | |
| Rooms | main room + 1 breakout | main room | |
| Included | lunch, tea and coffee, screen | room only | |
| Extra | dinner £32 a head | AV £150, catering from £28 | |
| Step-free | yes | ground floor only | |
| **Total for 40** | **£2,720** (40 × £68) | **£2,470** (£1,200 + £150 + 40 × £28 + …) | |
| Watch out | books up early | no parking | |

**My pick:** The Granary: everything in one price, step-free, near the station.
**Ask before booking:** <venue>: <the questions>.
```

Every figure from the venue's own page or reply, with the source in `venues.md`. Totals worked out, with the workings shown.

# The RSVP sheet

`event/rsvps.csv` starts with this header line:

```csv
name,contact,coming,meal,dietary,access,replied_on,notes
```

`coming` is `yes`, `no`, `maybe` or empty (no reply). `replied_on` YYYY-MM-DD. Never delete a row; a change of mind updates the row and the notes.

# The run sheet

```markdown
# Away day, Thursday 12 March 2026

**Venue:** The Granary, <address> · contact <name, phone>
**Organiser on the day:** <name, phone>

| Time | What | Where | Who |
|---|---|---|---|
| 09:30 | Arrive, coffee | Main room | |
| 10:00 | Welcome and the day's aim | Main room | <name> |
| … | | | |
| 16:30 | Close | | |

**Food:** lunch 12:30. 38 meals: 22 meat, 12 vegetarian, 4 vegan. Dietary needs sent to the venue (counts only).
**Travel:** trains from Leeds at 08:40 and 08:55; back 17:12.
**If something goes wrong:** <the venue contact, a backup plan for rain or no-shows>.
```
