# The receipts log

`finance/receipts-log.csv` starts with this header line:

```csv
expense_id,date,person,merchant,amount,category,receipt,status,reminders,last_reminder,notes
```

| Column | Holds |
|---|---|
| `expense_id` | The accounting tool's own reference for the expense. |
| `date` | The expense date, YYYY-MM-DD. |
| `person` | Who claimed it. |
| `merchant` | As the tool shows it. |
| `amount` | With currency, as recorded: `GBP 48.20`. |
| `category` | The tool's category. |
| `receipt` | `attached`, `matched: <where>` or `missing`. |
| `status` | `ok`, `chasing`, `question` or `resolved`. |
| `reminders` | How many reminders sent. |
| `last_reminder` | Date of the last, YYYY-MM-DD. |
| `notes` | One line on the latest. Replace it; don't let it grow. |

Never delete a row. After the number of reminders the brief allows, set the status to `question` and add it to `questions.md`.

# The reminder

One email per person, listing all their missing receipts:

```
Subject: Receipts for your expenses (2 missing)

Hi Tom,

Could you send me receipts for these when you have a moment?

- 14 Nov, Trainline, £48.20 (travel)
- 18 Nov, Pret A Manger, £11.40 (meals)

Forwarding the email receipt, or a photo of the paper one, is perfect.

Thanks,
<the person's name>
```

Plain, friendly and short. The second reminder says it's the second. Never threaten or mention consequences unless the person has written that wording themselves.
