# Lab structure

What goes inside each lab folder (`labs/NN-<name>/`, or `exercises/NN-<name>/`). Lab 00 follows the same shape; its specifics are in SKILL.md step 3.

```
labs/NN-<name>/
  README.md        # objective, purpose, task, conceptual questions
  COMPONENTS.md    # what each file in this folder is for
  fixtures/        # data or assets only this lab uses (omit if none)
  <starter files>  # what the learner edits: stubs that run but fail the check
  check.py         # the check (contract in SKILL.md step 3)
```

## README.md: what and why

Open with what the learner will be able to do and why it matters, before any instructions. A learner who knows the purpose can tell whether their solution actually meets it, not just whether it passes the check.

1. **Objective**: "After this lab you can…", the same wording as the TOC.
2. **Purpose**: 2–3 sentences on where this shows up in real work, and which source section it comes from.
3. **Task**: numbered steps. Name the file to edit and the command to run (`python3 check.py`).
4. **Questions**: the 2–3 conceptual questions, plus the spare marked "(retry)".

**Split long labs.** If a lab has more than about 3 sub-modules, or its README would go past about 150 lines, keep README.md as the index (objective, purpose, a list of parts) and put each part in its own file: `01-<part>.md`, `02-<part>.md`, … One long page hides where one step ends and the next begins. Separate parts give the learner a place to stop and come back.

## Fixtures

- Used by one lab only → `fixtures/` inside that lab.
- Used by two or more labs → `labs/_shared/`, and refer to it by relative path (`../_shared/orders.csv`). Copies drift apart, and then lab 3 quietly tests different data from lab 2.
- Keep them small enough to read in an editor, and make them deterministic: fixed seeds, no network calls at check time.

## COMPONENTS.md: what's in the folder

A short map, so the learner knows which files to touch and which to leave alone. One row per file or folder, including any shared fixtures the lab uses:

```markdown
| File | What it is | Edit it? |
|---|---|---|
| `query.sql` | your answer goes here | yes |
| `check.py` | runs your query and compares it with the expected rows | no |
| `fixtures/shop.db` | SQLite database with 3 tables | no |
| `../_shared/helpers.py` | output formatting used by every check | no |
```

## Date stamp: every generated markdown file

Every markdown file the skill writes (the topic README, SOURCES.md, each lab's README, COMPONENTS.md and part files, ANSWERS.md) ends with this line:

```markdown
_Updated: YYYY-MM-DD_
```

Use today's date, and change it whenever the file changes. Official docs move. The stamp lets the learner, or a later run that extends the topic, tell how old the material is compared with the sources.
