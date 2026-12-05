# Dates and deadlines

In a connected Google Sheet, use a tab called `Dates` with these columns. In the folder, `inbox/dates.csv` starts with this header line:

```csv
date,time,what,kind,from,amount,action,status,calendar,source
```

| Column | Holds |
|---|---|
| `date` | The date it happens or is due, YYYY-MM-DD. |
| `time` | HH:MM, or empty. |
| `what` | One line: "Nursery trip form due", "Dentist, Bridge Street". |
| `kind` | `appointment`, `bill`, `renewal`, `form`, `event`, `delivery`, `fine`, `other`. |
| `from` | Who it's from, as they sign. |
| `amount` | For bills and fines, as stated, with currency. |
| `action` | What the person needs to do, or empty. |
| `status` | `to do`, `done`, `not needed`, `passed`. |
| `calendar` | `drafted`, `added` or empty. |
| `source` | The email's sender and date: "nursery office, 4 Dec". |

Never delete a row. Mark it `done` or `passed`.

# Renewals

`inbox/renewals.csv` starts with this header line:

```csv
provider,covers,renews_on,new_price,last_price,look_again_on,best_alternative,checked_on,status,source
```

`status` is `noted`, `checked`, `switched`, `renewed` or `haggled` (from what the person tells you, or a confirmation email). Prices as stated, with currency. `best_alternative` names the provider and price, for the same cover. Never delete a row: next year's renewal is a new row.
