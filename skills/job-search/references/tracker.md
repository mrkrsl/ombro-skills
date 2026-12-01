# The tracker

One row per application. In a spreadsheet, the first row is these headings; in the folder, `job-search/tracker.csv` starts with this header line:

```csv
company,role,link,applied,status,last_update,contact,next_step,notes,file
```

| Column | Holds |
|---|---|
| `company` | The employer's name as they write it. |
| `role` | The job title from the listing. |
| `link` | The listing's address. |
| `applied` | The date it was sent, YYYY-MM-DD. Empty while it's a draft. |
| `status` | One of the statuses below. |
| `last_update` | The date anything last happened, YYYY-MM-DD. |
| `contact` | The person or address replies come from, once known. |
| `next_step` | What happens next and when, in a few words: "Interview 2026-12-11 10:00", "Chase if nothing by 2026-12-15". |
| `notes` | One line on the latest news. Replace it; don't let it grow. |
| `file` | The application's file in `job-search/applications/`. |

## Statuses

| Status | Means |
|---|---|
| `Drafted` | Written, waiting for the person to send or approve. |
| `Applied` | Sent. |
| `In conversation` | They've replied and it's moving: a call, a request for more. |
| `Interview` | An interview is booked. |
| `Offer` | An offer has been made. |
| `Closed: no` | They said no. |
| `Closed: withdrawn` | The person withdrew. |
| `Closed: no reply` | Nothing after six weeks; the person agreed to let it go. |

Never delete a row. Suggest a chase in `next_step` when an application has had no reply for two weeks.
