# Use gh or glab cli depend on the type of origin

- Use this skill: `github/gh-stack`

- If this skill is not installed, do not block. Fall back to plain git with worktrees (see SKILL.md) and mention in your report that gh-stack was unavailable. To install it, only if the user asks:

```bash
  gh extension install github/gh-stack
```

- `gh` for PR/CI work only works when the origin is GitHub and the network is reachable. If not, report that PRs and CI were not handled.
