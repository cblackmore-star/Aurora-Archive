# The Aurora Archive — Membership Administration System

**Python · Tkinter · SQLite · Desktop application**  
**Developer:** Carolyn Blackmore

A multi-screen membership administration application built as part of my Level 5 Python programming studies and adapted for my software-development portfolio. The project demonstrates practical GUI design, input validation, SQL queries, data persistence and reporting.

## Features

- **Main Menu:** Navigation between the application screens.
- **Member Registration:** Input fields, membership/payment plans, optional extras, library card controls, form validation and confirmation.
- **Member Search:** Search by member details, membership plan and payment plan, with exact/partial matching and tabular results.
- **Membership Statistics:** Member counts, membership categories, payment frequencies and income summaries sourced from SQLite.
- **Help:** Instructions for using the application.

## Screenshots

Screenshots from the demonstration build:

![Aurora Archive main menu](docs/screenshots/main-menu.png)

- [Membership registration](docs/screenshots/membership-registration.png)
- [Member search](docs/screenshots/member-search.png)
- [Membership statistics](docs/screenshots/membership-statistics.png)

## Wireframes and interface design

The [wireframe portfolio document](docs/wireframes.pdf) illustrates the proposed screens, navigation and accessibility considerations from the initial design stage. An [editable Word copy](docs/wireframes.docx) is also included. These reflect the original design work, which evolved during implementation.

## Run locally

Requires **Python 3** with Tkinter (the standard Python GUI toolkit). Tested during development on Windows; Python 3.14 was used for the original coursework.

1. Download or clone this repository and extract the files if downloaded as a ZIP.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python aurora_archive.py
   ```

The first run automatically makes `aurora_archive.db` from the **fictional demonstration dataset** in `demo_data/`. Subsequent additions or changes are stored in your local copy only. The local database is excluded from Git via `.gitignore`.

If you want to reset the demonstration data, close the application and delete `aurora_archive.db`; it will be recreated the next time you run the program.

No third-party Python packages are required. A Python installation without Tkinter will need Tk support enabled.

## Project structure

```text
Aurora-Archive/
├── aurora_archive.py              # Main GUI application
├── images/                        # Application artwork
├── demo_data/
│   └── aurora_archive_demo.db      # Fictional sample data (safe for demonstration)
├── docs/
│   ├── architecture.md
│   ├── test_plan.md
│   ├── wireframes.pdf
│   ├── wireframes.docx
│   └── screenshots/                   # Captures from the working application
├── .gitignore
└── README.md
```

## Technical approach

- **Tkinter and ttk:** Multi-screen interface and searchable result tables.
- **SQLite via sqlite3:** Parameterised insert and search queries, and aggregate statistics.
- **Validation and event handling:** Controls, error feedback and form behaviour.
- **State management:** Tkinter variables for input controls and filters.

## Portfolio context

This project was originally developed for **BIT502 Fundamentals of Programming** at the Open Polytechnic of New Zealand. The portfolio edition removes student identifiers and substitutes explicitly fictional records for the assessment's sample data. It retains the original application's functionality and graphical design while improving file path handling and local data separation.

**Note:** This is a desktop application, not a hosted website. The source code and documentation can be reviewed on GitHub; to interact with the app, run it locally on a computer with Python and Tkinter.

## Future enhancements

Potential improvements include unit tests, packaging as a desktop executable, separating database operations from interface code and improving accessibility.

## Artwork and attribution

The images come from the project submission. Confirm that you have permission to redistribute the artwork before publishing a public copy. No third-party licence is asserted here.
