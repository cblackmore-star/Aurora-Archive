# Architecture and development notes

## Overview

The Aurora Archive is a Python desktop application built with Tkinter and SQLite. In its current version, the screen-building routines and database logic are contained in `aurora_archive.py`.

### Main functions

| Function | Responsibility |
|---|---|
| `show_main_menu()` | Display the main navigation screen |
| `show_new_member()` | Display member registration, pricing and validation |
| `show_search_members()` | Search member records with optional filters |
| `show_statistics()` | Query and display member and income summaries |
| `show_help()` | Display user guidance |
| `clear_content_frame()` | Replace current screen content |
| `clear_search_filters()` | Reset search filter variables |

### Data flow

1. The user navigates to a screen via the sidebar or main menu.
2. Tkinter controls collect selections and input values.
3. On submission or search, validation and parameterised SQL queries operate on the local SQLite `Memberships` table.
4. GUI widgets display confirmations, filtered records or statistics.

### Demonstration data and privacy

`demo_data/aurora_archive_demo.db` contains fictional demonstration records, not the records included with the original course submission. The app copies this database into `aurora_archive.db` on first run. Only the sample database is tracked, preventing later user-entered membership details from being accidentally pushed to GitHub.

### Design evolution

This portfolio edition preserves the existing structure to accurately showcase the completed coursework. A future refactor could introduce separate modules for UI, validation, SQL access and calculation rules.
