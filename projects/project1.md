# Intern Project Brief
**Issued by:** Engineering Team
**Date:** June 5, 2026
**Assignee:** Prince

---

## 1. Business Context

We run a small internal tool that multiple team members use to log and query their daily work activity. Right now, everything gets dumped into a shared JSON file with no structure or querying capability. The data is getting messy — duplicates, inconsistent entries, no way to pull useful summaries. We need a clean CLI tool that manages this data properly.

---

## 2. Project Goal

Build a command-line **Work Log Manager** that lets users add, view, filter, and summarize daily work entries — operating entirely on in-memory data loaded from a JSON file, using only what is available in the Python standard library.

---

## 3. Functional Requirements

**Entry Management**
- A user can add a new work log entry. Each entry must capture: date, category (e.g. `"bug"`, `"feature"`, `"review"`), description, and time spent in minutes.
- A user can delete an entry by its ID.
- Duplicate entries (same date + category + description) must be automatically rejected at insert time.

**Querying**
- A user can list all entries filtered by one or more of: date range, category, minimum time spent.
- A user can retrieve a single entry by ID.
- All queries are handled through a dispatcher function that routes to the correct operation based on a command string — not through if/else chains in `main()`.

**Summaries**
- A user can request a summary report that returns: total entries, total time logged, time logged per category, and the top 3 most active dates by time.
- The summary must be computed from the live in-memory data, not re-read from file each time.

**Persistence**
- On startup, data is loaded from `worklog.json` if it exists.
- On any write operation, the updated state is saved back to `worklog.json`.

---

## 4. Non-Functional Requirements

- All logic must live in named functions. Nothing of substance happens at module level except the `main()` call.
- No global variables. State is passed explicitly between functions.
- The CLI must handle bad input (wrong command, missing arguments, invalid date format) without crashing — it must print a clear error message and continue running.
- Code must be a single `.py` file.

---

## 5. Constraints

- Standard library only. No `pandas`, no `click`, no external packages.
- No classes or OOP. This project uses only what has been covered so far.
- No database. JSON file is the only persistence layer.
- The dispatcher must use a data structure to map command strings to functions — not a chain of conditionals.

---

## 6. Acceptance Criteria

- [ ] Adding a valid entry saves it to file and confirms to the user.
- [ ] Adding a duplicate entry is rejected with a message — no crash, no silent ignore.
- [ ] Filtering by date range returns only entries within that range, verified with at least 10 manually inserted entries across different dates.
- [ ] The summary report produces correct totals — manually verifiable by checking the raw JSON.
- [ ] Providing an unknown command prints usage instructions and does not exit the program.
- [ ] Deleting a non-existent ID produces a clear error, not a crash.
- [ ] Running the script fresh with no `worklog.json` present works without errors.

---

## 7. Deliverables

1. `worklog.py` — the complete, runnable CLI tool.
2. `README.md` — usage instructions covering every supported command with example inputs and expected outputs. Written as if for a non-technical team member.
3. A `worklog.json` sample file pre-populated with at least 15 realistic entries spanning multiple categories and dates, suitable for demo purposes.

---

## 8. Stretch Goals *(only if core is complete and solid)*

- Export the summary report to a `.txt` file with a timestamped filename.
- Add an `undo` command that reverses the last write operation (add or delete).
- Support multi-category filtering (e.g. return entries that are `"bug"` **or** `"review"`).

---

## 9. Deadline Expectation

**3 to 4 working days.**

Day 3 should be a working, testable tool. Day 4 is for edge case hardening, the README, and the sample data file. If you reach Day 4 with core features still incomplete, the stretch goals are dropped — correctness over features.

Come to the Day 4 check-in prepared to walk through any function in the codebase and explain what it does and why it's structured that way.
