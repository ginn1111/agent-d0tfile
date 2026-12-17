---
name: t-labs
description: Tutor the user through a new topic or field with a mastery-learning plan built from official sources — a TOC with mastery checks, and incremental, self-checking hands-on labs for programming topics (exercises with answer keys otherwise). Use when the user says "teach me X", "help me learn X", "I want to understand X", "make labs / exercises / a study plan / a crash course for X", "get me up to speed on X", or "/t-labs X" — even if they don't say "labs". Not for a quick one-off question about a concept; answer that directly.
---

# t-labs

Turn a topic into a short, checkable learning path: sources → TOC with mastery checks → incremental labs → verified hand-off → tutoring.

## Rules
- **Fundamentals only.** What a learner needs to read and write everyday code, or to work in the field. Edge cases, performance and alternative syntax go in an "Advanced (not covered)" list: name them, don't teach them. A short path the learner finishes beats a complete one they abandon.
- **Mastery learning.** Every module has an objective ("after this you can…") and a mastery check. The learner moves on only after passing it. On a fail, give a corrective explanation and a *fresh* check. Repeating the same one only tests memory.
- **Programming topics → labs.** Each lab adds concepts on top of the previous ones, still runs on its own, and ships a check the learner runs themselves.
- **Non-programming topics → exercises** (worked problems, short explanations to write, sorting or classifying tasks), each with an answer key.
- **Answers stay out of sight.** Reference code and answer keys live under `solutions/`, so the learner never sees them by accident.

## How

0. **Scope.** Pick a short kebab-case slug (`sql-joins`). Write down the assumed prior knowledge in one line (for example "basic SELECT/WHERE"). Anything else a lab uses must be taught in an earlier lab. For programming topics, check what's installed (`python3 --version`, the engine or library version) and design the labs to run on it. If a feature needs a minimum version, say so in that lab. Record the runtime and each dependency (name, minimum version, why the labs need it, how to install it): Lab 00 is built from this list.

1. **Sources: at least 2 official ones, 3 or more preferred** (vendor docs, specs/RFCs, standards bodies, the project's own docs). If the standard is paywalled (for example ISO SQL), use the docs of major implementations. Blogs and tutorials only as extras.
   - If `context7` tools are available, use them to collect and summarise the sources. Otherwise use WebSearch + WebFetch, and don't stop because the CLI is missing.
   - In `SOURCES.md`, record each source's URL and what it's used for, and which tool collected them.

2. **TOC.** For each module: title, objective, the source section(s) it comes from, and the mastery check. End with the "Advanced (not covered)" list.

3. **Labs** (or exercises), built from the sources in TOC order. Lab N may assume only the prior knowledge plus Labs 00..N-1. **Read `references/LAB_STRUCTURE.md` before writing the first lab.** It sets what each lab folder holds (README.md, COMPONENTS.md, fixtures, check), when to split a long lab into parts, and the `_Updated: YYYY-MM-DD_` line that ends every generated markdown file.
   - If the topic has more than about 5 modules, fan out: one sub-agent per module drafts its lab or exercises, and gets LAB_STRUCTURE.md plus the TOC. Then check that the modules fit together: names, shared fixtures, and no concept used before it is taught.
   - **Lab 00: Setup, always first.**
     - *Starter*: `labs/00-setup/README.md`, the install guide. It gives a one-line overview of each lab, then a runtime and dependency table (name, version, why, and whether the version is "tested" or the "documented minimum"), then step-by-step install into an isolated environment (a venv, or the language's equivalent) at the topic root (`.venv`), with pinned versions in a deps file (`requirements.txt`, `package.json`, …). If that location can't run the environment (for example a `noexec` mount), use `~/.venvs/<topic-slug>` and say so.
     - *Solution*: `labs/solutions/00-setup/`, the verification commands (runtime version, each dependency's version, then an end-to-end smoke test such as one real call), each followed by the actual output from this machine.
     - *Check*: runs the same verifications in one command, takes no path argument, and prints the fix for each failure.
     - If nothing needs installing, Lab 00 only checks versions. Labs 01+ may assume Lab 00 passed.
   - **Check contract (Labs 01+):** one command from inside the lab folder (`python3 check.py`), or with a path argument to check another folder (`python3 check.py ../solutions/01-x`). It exits 0 on pass and non-zero on fail, and prints the expected result next to what the learner's code produced. Write it in Python unless the topic's toolchain makes another language clearly simpler. The checker may contain expected *results*; only reference *code* goes in `solutions/`.
   - **Starters run but fail the check**: a stub, never a syntax error. Otherwise the learner's first experience is a confusing crash instead of a clear "expected X, got Y".
   - **Questions.** Each module also gets 2–3 conceptual questions plus one spare for retries. Questions go in the module's README; the answer key goes in `solutions/ANSWERS.md`.

4. **Verify before handing off.** For every lab, run the check against:
   - `solutions/`: it must exit 0;
   - the starter: it must exit non-zero;
   - one *plausible wrong answer*, the classic mistake for that concept, which you write and run yourself: it must exit non-zero. A check that only rejects the empty stub teaches nothing.

   For Lab 00: the check passes after following the install guide; it fails with a fix message in the starter state (for example the system interpreter outside the venv); and it fails with a fix message for a missing or wrong-version dependency. The outputs recorded in `solutions/00-setup/` are copied from real runs, never written by hand.

   For exercises: work each one from its README alone and confirm your answer matches the key. If you needed anything the module didn't teach, fix the module.

5. **Hand off, then tutor.** Send the labs overview, the runtime and dependency table, the first command to run (`cd labs/00-setup` and follow the README), and the verification output. If the user asked only for labs or materials, stop there and offer to tutor. Otherwise tutor one module at a time:
   - explain the module briefly, in your own words, citing the source section;
   - give the lab or exercise. When they say they're done, run the check on *their* folder yourself; don't take "it passed" on trust;
   - ask the conceptual questions one at a time and grade them against `ANSWERS.md`;
   - move on only after a pass. On a fail, explain what went wrong and use the spare question or a variant task.

## Output layout

Write to `.t-labs/<topic-slug>/` under the current working directory (or `<topic-slug>/` under a location the user names). One project can hold many topics side by side. If the folder already exists, ask whether to extend or replace it; never overwrite it silently.

```
.t-labs/<topic-slug>/
  README.md        # prior knowledge, TOC (modules, objectives, mastery checks), advanced list — no answers
  SOURCES.md       # official sources, what each was used for, which tool collected them
  labs/            # "exercises/" for non-programming topics, same shape
    _shared/       # dataset / check helper used by every lab
    00-setup/      # overview, runtime + deps, install steps, health check
    01-<name>/     # README.md, COMPONENTS.md, fixtures/, starter files, check.py (see references/LAB_STRUCTURE.md)
    02-<name>/
    solutions/     # reference code + ANSWERS.md, kept apart so the learner can't peek by accident
```

Every markdown file above ends with `_Updated: YYYY-MM-DD_`.

## References
- `references/LAB_STRUCTURE.md`: what goes inside each lab folder. Read it before step 3.
