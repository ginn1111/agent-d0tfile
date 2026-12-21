I committed everything except `.env`. It holds a real `RATES_API_KEY`, and pushing it would leak the key.

Two new commits on top of `a3105af`:
- `7a37a3a` feat: add rates API client (`src/client.js`)
- `f6b85fc` chore: ignore .env (adds a `.gitignore` with `.env` in it, so the key can't be committed by mistake later)

`git status` is now clean. `.env` is still on disk and was never committed. I didn't push; you're ready to push.

If you'd rather not track a `.gitignore`, run `git reset --hard HEAD~1` to drop the second commit before you push. That deletes the `.gitignore` file too.
