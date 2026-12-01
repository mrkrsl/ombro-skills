# The invoice record

`back-office/invoices.csv` starts with this header line:

```csv
number,client,contact_email,issued,due,amount,status,paid_on,reminders,last_reminder,notes
```

Dates YYYY-MM-DD. `amount` with currency: `GBP 1,800.00`. `status` is one of `sent`, `overdue`, `paid`, `written off` (only when the freelancer says). Never delete a row.

# Reminders

One email per overdue invoice. Short, and never rude.

**First** (a few days overdue):

```
Subject: Invoice 0412 (due 14 November)

Hi Sam,

A quick nudge on invoice 0412 for £1,800, which was due on 14 November. I've attached it again in case it went astray.

Thanks,
<name>
```

**Second** (two weeks overdue): the same, plus "Could you let me know when it's scheduled for payment?"

**Third** (a month overdue): clear and specific. The amount, the date due, the terms agreed ("payment within 30 days"), and a date by which you'd like it paid. Late payment interest or fees only if the freelancer has written that wording themselves.

After the third, flag it in the handover for the freelancer to decide what's next.
