---
name: review-guide
description: Build a step-by-step reading guide so a human can review a pull request efficiently. Use this whenever the user asks for a review guide, a review plan, a "how should I review this PR" walkthrough, or says they want to review a PR and don't know where to start, even if they don't explicitly say "guide". Also use it for large or unfamiliar PRs where the human needs to know what to read first.
---

# Rules

- If it is unclear which pull request to review (no number, branch, or URL given and more than one is plausible), ask the human before doing anything else.
- Check that the pull request's CI checks are green first. If they are failing or still pending, STOP and report the status. A review guide built on code that does not pass its checks sends the human to read the wrong things.

# How

1. **Find the core change.** Read the PR title, description, and diff. Write one or two sentences saying what the PR fundamentally changes. Everything else in the guide serves that summary.

2. **Sort every changed file into one of three types, and treat each type differently:**
   - **Comment-only** (docs, changelog, comments, formatting): skip. Do not put these in the guide.
   - **Helper** (small utilities, renames, plumbing, generated or boilerplate code): give one descriptive sentence saying what it does. Only expand it into the guide if its logic is tied to the core change. Then it gets its own step.
   - **Code** (the logic that changes behaviour): find the roughly 20% of the logic that decides the roughly 80% of the behaviour and boundaries. These are the places where bugs and design decisions live. Point the human at those lines, not the whole file.

3. **Order the review plan.** Decide what the human should read first and what comes next, so each step builds on the one before. Usually this starts from the entry point or the interface the core change exposes, then moves to the internals. Keep the plan short: a reviewer should be able to finish it in one sitting.

4. **Write each step with an ID, structured like a red-green TDD cycle.** Use IDs like `R1`, `R2`, `R3`, so the human can reply with "R2 looks wrong" or ask about a specific step. Each step has:
   - **Red (the problem):** what could go wrong at this point, or what the reviewer must verify, with the file and function or line range. Phrase it as the failing behaviour a test would catch (for example, "a 503 after the charge succeeded will retry and charge twice").
   - **Green (the fix in the change):** the core code snippet from the PR that addresses the red point, shown inline in the guide. Show the snippet for every code-related step; do not just point at line numbers. Keep each snippet to the few lines that carry the logic. If the human's feedback on this step is needed, say what they should confirm.
   - **Questions for the implementer:** if the code looks wrong or ambiguous at this step, write the exact question the reviewer can send to the implementer, ready to paste (for example, "Does every caller of `charge()` pass an `idempotency_key`?"). Do not leave the reviewer to work out what to ask.

# Output format

Start with the core change summary, then the numbered steps, then a short list of any helper files (one sentence each). Keep the whole guide to what the human needs. Do not restate the diff.

```
Core change: <one or two sentences>

R1. <summary> — <file:lines>
    Red: <the problem or what must be verified>
    Green: <core code snippet that fixes it>
    Reviewer question (if code is wrong or ambiguous): <paste-ready question for the implementer>
R2. ...

Helpers: <file> — <one sentence>
```

If there are open questions for the human (ambiguous PR target, unclear intent), ask them at the top before the guide.
