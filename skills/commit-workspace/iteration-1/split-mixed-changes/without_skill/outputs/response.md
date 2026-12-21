I split it into three commits on `main` (nothing pushed):

1. `eb6958e` **fix(math): divide instead of multiply in divide()**: `src/math.js`. `divide()` now returns `a / b` and throws on division by zero.
2. `d1c1bed` **feat(stats): add mean() helper**: new `src/stats.js`.
3. `22e27a8` **docs(readme): add usage example for mean()**: `README.md`.

The working tree is clean. `mean()` uses `add`, not `divide`, so the commits don't depend on each other, but they're ordered so the README example comes after the function it documents.

One thing I noticed: the README still says "libary" (it should be "library"). That typo was already there, so I left it alone.
