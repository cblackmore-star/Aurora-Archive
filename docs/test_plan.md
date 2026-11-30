# Manual test plan

These are **recommended checks** for someone evaluating the application, not claims of automated test results.

| ID | Test | Expected behaviour |
|---|---|---|
| T01 | Launch the app | Main menu opens with navigation and artwork |
| T02 | Open New Member | Registration fields and controls are displayed |
| T03 | Submit blank/incorrect values | Validation feedback is shown; invalid form is not saved |
| T04 | Register a valid demonstration member | Confirmation appears and the local SQLite database is updated |
| T05 | Search using a first-name fragment | Matching fictional demonstration records are returned when partial matching is selected |
| T06 | Search by membership or payment plan | Result list matches the selected filter |
| T07 | Clear search filters | Search fields and dropdowns return to defaults |
| T08 | Open Statistics | Counts and summaries are calculated from SQLite |
| T09 | Open Help | Instructions and navigation remain available |
| T10 | Close and relaunch app | Previously saved local member records persist |

**Notes:** Use invented names and contact details for testing. Do not enter real personal information into a copy that you intend to share.
