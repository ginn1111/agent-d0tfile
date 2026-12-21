---
name: review-guide
description: Build a step-by-step reading guide so a human can review a pull request efficiently, where every step tries to break the change and backs its verdict with evidence from the PR (tests, CI runs, screenshots). Use this whenever the user asks for a review guide, a review plan, a "how should I review this PR" walkthrough, or says they want to review a PR and don't know where to start, even if they don't explicitly say "guide". Also use it for large or unfamiliar PRs where the human needs to know what to read first.
---

# Rules

- If it is unclear which pull request to review (no number, branch, or URL given and more than one is plausible), ask the human before doing anything else.
- Check that the pull request's CI checks are green first. If they are failing or still pending, STOP and report the status. A review guide built on code that does not pass its checks sends the human to read the wrong things.
- Every claim in a step, whether "this is broken" or "this is correct", must point at something that exists in the PR: a line of code, a test, a CI log, a screenshot or recording in the description, or a comment thread. Do not invent evidence. If none exists, say so; missing proof is a finding in itself.

# How

1. **Find the core change.** Read the PR title, description, and diff. Write one or two sentences saying what the PR fundamentally changes. Everything else in the guide serves that summary.

2. **Collect the evidence the PR already carries.** Before writing steps, gather what could prove or disprove behaviour: test files added or changed in the diff (and existing tests that cover the touched code), the CI run and its logs, screenshots or recordings in the PR description, and review comments. You will match these to steps later, so note which test exercises which function.

3. **Sort every changed file into one of three types, and treat each type differently:**
   - **Comment-only** (docs, changelog, comments, formatting): skip. Do not put these in the guide.
   - **Helper** (small utilities, renames, plumbing, generated or boilerplate code): give one descriptive sentence saying what it does. Only expand it into the guide if its logic is tied to the core change. Then it gets its own step.
   - **Code** (the logic that changes behaviour): find the roughly 20% of the logic that decides the roughly 80% of the behaviour and boundaries. These are the places where bugs and design decisions live. Point the human at those lines, not the whole file.

4. **Order the review plan.** Decide what the human should read first and what comes next, so each step builds on the one before. Usually this starts from the entry point or the interface the core change exposes, then moves to the internals. Keep the plan short: a reviewer should be able to finish it in one sitting.

5. **For each step, try to prove the implementation wrong before you accept it.** Act as an adversary. Pick the concrete input, state, or sequence most likely to break this piece of logic (a boundary value, an off-by-one, an error raised halfway through, a concurrent call, an empty list, a retry after a partial success) and trace it through the PR's code. Then check whether the PR's own tests or CI already cover that input. The step ends with one of three verdicts:
   - **Wrong:** you found an input that produces the wrong result. Report what goes wrong, and show the evidence from the PR: the code lines that produce the bug, with the input traced through them, plus any test that misses the case or asserts the wrong thing, or a CI log line that shows it. The reviewer should be able to see the bug without re-deriving it.
   - **Holds:** your attack failed, and something in the PR proves it. Keep the normal step (Red, Green) and add **Proof**: the test that exercises the red scenario (file, test name, and the key assertion lines), the CI job where it passed, or for UI changes the screenshot or recording in the PR that shows the behaviour. The proof has to cover the red scenario itself. A passing test that never hits the risky input proves nothing about it.
   - **Unproven:** the code looks right when you trace it, but nothing in the PR demonstrates it. Show Red and Green, state plainly that there is no proof, and name the test or screenshot that would close the gap.

   This matters because a reviewer's time is best spent on what is actually broken or unverified. A guide that says "looks fine" without proof leaves them to redo the work, and a guide that cries wolf without evidence gets ignored.

6. **Write each step with an ID, structured like a red-green TDD cycle.** Use IDs like `R1`, `R2`, `R3`, so the human can reply with "R2 looks wrong" or ask about a specific step. Each step has:
   - **Red (the problem):** what could go wrong at this point, or what the reviewer must verify, with the file and function or line range. Phrase it as the failing behaviour a test would catch (for example, "a 503 after the charge succeeded will retry and charge twice").
   - **Verdict:** Wrong, Holds, or Unproven, from step 5.
   - **Green (the fix in the change):** the core code snippet from the PR that addresses the red point, shown inline in the guide. Show the snippet for every code-related step; do not just point at line numbers. Keep each snippet to the few lines that carry the logic. For a Wrong step, this is the snippet that contains the bug.
   - **Proof or Evidence:** for Holds, the test/CI/screenshot that proves it; for Wrong, the traced input and the PR artifacts that show the failure; for Unproven, "none in the PR" plus what is missing.
   - **Questions for the implementer:** if the code is wrong, unproven, or ambiguous at this step, write the exact question the reviewer can send to the implementer, ready to paste (for example, "Does every caller of `charge()` pass an `idempotency_key`?"). Do not leave the reviewer to work out what to ask.

# Output format

Start with the core change summary and a one-line verdict tally that names the Wrong steps, so the reviewer knows where to look first. Then the numbered steps, then a short list of any helper files (one sentence each). Keep the whole guide to what the human needs. Do not restate the diff.

```
Core change: <one or two sentences>
Verdicts: <n> wrong (R?, R?), <n> unproven (R?), <n> hold

R1. <summary> — <file:lines>
    Red: <the problem or what must be verified>
    Verdict: Holds
    Green: <core code snippet that fixes it>
    Proof: <test file::test name + key assertion lines | CI job + result | screenshot link>

R2. <summary> — <file:lines>
    Red: <the problem>
    Verdict: Wrong
    What's wrong: <concrete input → actual result vs. expected result>
    Green: <the PR snippet that contains the bug>
    Evidence: <input traced through the snippet; test that misses or mis-asserts the case; CI log line>
    Reviewer question: <paste-ready question for the implementer>

R3. <summary> — <file:lines>
    Red: <the problem>
    Verdict: Unproven
    Green: <core code snippet>
    Proof: none in the PR — <the test or screenshot that would prove it>
    Reviewer question: <paste-ready question asking for that proof>

Helpers: <file> — <one sentence>
```

If there are open questions for the human (ambiguous PR target, unclear intent), ask them at the top before the guide.
