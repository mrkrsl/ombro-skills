# The registers

Each file starts with its header line. Dates YYYY-MM-DD. Never delete a row.

## Members: `club/members.csv`

```csv
member_no,name,email,joined,type,fee,renews,status,notes
```

`type` as the club has them (full, concession, family, honorary). `status` is `active`, `due`, `lapsed` or `left`.

## Badges: `club/badges.csv`

```csv
badge_no,member_no,issued,notes
```

Numbers run on from the highest ever issued. A lost badge gets a new number, with the old one noted.

## Actions: `club/actions.csv`

```csv
meeting,action,owner,due,status,done_on,evidence,chases,notes
```

`meeting` is the meeting's date. `status` is `open`, `done`, `dropped` (only when the committee says) or `unclear`. `evidence` says how you know it's done.

# The actions report

```markdown
# Actions before the meeting on 2026-12-14

**From 12 October:** 9 actions. 6 done, 2 open, 1 overdue.

## Overdue
- Insurance renewal (Geoff, due 2026-11-30). Chased twice.

## Open
- Book the spring fair hall (Ruth, due 2027-01-15).
- …

## Unclear
- "Look into the website": no owner or date in the minutes.

## Done since last time
- New badge design agreed (Anne, 2026-11-02; her email of that date).
```
