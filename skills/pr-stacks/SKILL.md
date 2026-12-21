---
name: pr-stacks
description: Use whenever the user wants to split, break down, or stack a large code branch into small, reviewable pull requests that build on each other. Trigger on phrases like "split this branch", "break this into PRs", "stacked PRs", "PR stack", "dependent PRs", "this branch is too big to review", or "make this reviewable", even when the user doesn't say "stack".
---

# Rules

- Ask the user which branch the work merges into (base, e.g. `main`) and which branch to split. If the request already names both, don't ask again.
- Run the canonical verify commands on the base branch before anything else. If the baseline is red, STOP immediately, create no branches, and report the failing test(s) to the user.
- The user must approve the split plan before you start breaking the branch down. If the request already approves the plan (e.g. "I approve, go ahead"), proceed without waiting. Otherwise show the plan and wait.

# How

- Explore the features in the branch and build a mental model of the boundaries (feature, bug fix, refactor, chore, ...). Commit messages are not reliable boundaries, so split by content. If you can't tell what a change belongs to, ask.
- Build the plan as a graph: one branch per boundary, each based on the one before it.
- Break the large branch down using the pull request stacking technique, with a git worktree per step so the original branch stays untouched.
- Verify each split branch with the canonical verify commands. If a branch is red, investigate and alert the user.
  - A branch that depends on another must not be built on a red parent. If the parent is red, STOP and report.
- Confirm the final branch's tree matches the original branch (`git diff <original> <tip>` is empty), so nothing was dropped or added.
- Push each green branch to the remote, in stack order.
- CI: watch the pipeline only if you can reach it (e.g. `gh` works and the remote is GitHub). If you can't, say so in your report. Never claim CI is green without checking it.
- Tooling: if the `gh stack` extension or the `gh-stack` skill is missing, do the stacking with plain git and worktrees, and say that in your report. Don't block on installing it unless the user asks for it.

# Tear down

- Remove every worktree you created (`git worktree remove`), then confirm with `git worktree list` that only the main checkout remains.
- Report: the stack (branch, base, commit, what it changes), verify results per branch, pushed refs, and anything you couldn't do (PRs, CI).
