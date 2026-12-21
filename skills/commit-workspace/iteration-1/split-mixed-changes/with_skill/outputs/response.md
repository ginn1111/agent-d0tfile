I split it into three commits, committed as `Test Dev <testdev@example.com>` (this repo's local git identity):

1. `48ffada` **fix(math): divide instead of multiply and guard against zero**. `divide()` now returns `a / b` and throws on `b === 0`.
2. `c35a1a8` **feat(stats): add mean() helper**. This adds the new `src/stats.js`.
3. `883d26e` **docs(readme): add mean() usage example**

The README commit comes after `mean()` so the usage example never points at code that doesn't exist yet. The working tree is clean and nothing was pushed.

One small thing: the README still says "libary" (should be "library"). I left it alone because you didn't change that line.
