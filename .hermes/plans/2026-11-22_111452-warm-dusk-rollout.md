# Plan — Roll the Warm Dusk palette out to every workspace tool (feat-009)

## Goal

Replace the Black & Ruby hex values with the Warm Dusk palette in every Theme Registry Target. That covers the terminal tools (kitty, Neovim, herdr, yazi, lazygit, starship, Hermes skins) and the desktop (i3/xborders, polybar, rofi, dunst/picom, neofetch). Everything stays covered by the drift test, and a new contrast test guards eye comfort.

## Current context / assumptions

Read these before touching anything.

- **Repos**
  - `A=/home/thuan-aioz/tools/agent-d0tfile` holds the Theme Registry, the theme files, the tests and the installer.
  - `D=/home/thuan-aioz/tools/d0t_file` holds the live desktop configs, symlinked from `~/.config`.
  - `/home/thuan-aioz/.config/dunst/dunstrc` is **not in any git repo**, so back it up by hand (Task 9).
- **HOME trap.** Hermes sessions set `HOME` to `/home/thuan-aioz/.hermes/profiles/cindy/home`. Always use absolute `/home/thuan-aioz/...` paths, and prefix installer runs with `HOME=/home/thuan-aioz`. The drift test already resolves `~` through `pwd` (`LOGIN_HOME`).
- **Source of truth for the new hex values.** `A/sketches/005-warm-dusk/warm-dusk.palette` was picked by Gin on 2026-11-22. It has the same 35 Colour names, in the same order, as `A/themes/cindy/black-ruby.palette`. Old and new palettes share only `#000000` (`shadow`, the same name in both), so a single-pass name-keyed substitution is safe.
- **How the Registry works** (ADR `docs/adr/0001-theme-registry-reference-not-generator.md`). It is a reference, not a generator:
  - Every Target file holds literal hex.
  - `tests/test_theme_cindy_palette.py` fails on any hex not in the palette, the "Stray Colour".
  - The Targets table in `themes/cindy/REGISTRY.md` lists 17 files, 7 of them under `D` plus `dunstrc`.
- **Hex the drift test cannot see** (must be edited by hand):
  - `D/configs/picom/dunst-rail.glsl` writes colours as `vec3(0x..)`.
  - `A/themes/cindy/nvim/bearded.lua` and `lualine.lua` pull colours from the upstream `bearded` plugin (flavour `black-&-ruby`), so Neovim would stay ruby after a hex swap.
- **Installer hazard.** `scripts/install_theme_cindy.py` (`make theme-cindy`) rewrites `palette = .*` in starship to `"black_ruby"`. The live `D/starship.toml` now uses `palette = "cindy"` with `[palettes.cindy]`, so running `make theme-cindy` today would break the prompt. Task 3 fixes this before any real install.
- **Pre-existing uncommitted work.** Do **not** mix it into theme commits.
  - In `D`: `starship.toml` (a full rewrite to `[palettes.cindy]`), `configs/herdr/config.toml` (annotate keybindings, outside the theme block), `configs/kitty/kitty.conf` (cell_width), `configs/fish/*`, `configs/nvim/lazy-lock.json`, `claude/*`.
  - In `A`: `themes/cindy/REGISTRY.md` (the "starship (live)" Target and prose), `pi/README.md`, and untracked `sketches/` and `skills/`.
- **Decisions made in this plan.** Gin can override them; see Open questions.
  1. **Replace, don't coexist.** Warm Dusk becomes *the* palette. Black & Ruby stays recoverable through the local git tag `theme-black-ruby` (Task 1). This matches "the theme that I apply into all workspace tools". A switchable second theme would double every Target and break the one-palette drift test.
  2. Rename `black-ruby.palette` → `warm-dusk.palette`, because it is the one file every Target comment points at.
  3. **Keep the other identifiers for now:** `black_ruby.conf`, `black-ruby.rasi`, skin names `black-ruby-cindy`/`black-ruby-ginb`, starship `[palettes.black_ruby]`, and the neofetch `$ruby` variable. Renaming them means installer, Hermes config and test churn, so it goes on a separate `not-started` card, feat-010.
  4. **Neovim** moves from `bearded` to `mini.base16`, fed with literal Warm Dusk hex. `mini.nvim` is already installed (`nvim-mini/mini.nvim`).
- **Baseline:** `./init.sh` is green with 27 tests.
- **GUI rule:** all GUI work happens on the i3 display: `DISPLAY=:2 XAUTHORITY=/home/thuan-aioz/.Xauthority`. Never use `:0` (GNOME).

Warm Dusk (copy of `sketches/005-warm-dusk/warm-dusk.palette`):

| Group | Colours |
|---|---|
| base | bg `#1d1a17` · bg_alt `#181614` · bg_mid `#1a1815` · bg_agent `#1f1a18` · bar `#26211c` · border `#121010` · surface `#2a2520` · rule `#3b332a` |
| text | fg `#d6cbb8` · fg_bright `#ebe2d2` · sub `#b3a894` · dim `#807663` · ghost `#5c5447` |
| signal | accent `#d9a05b` · err `#cf6b6b` · warn `#e3876a` · ok `#a3b371` · info `#8fb3b0` |
| spare | purple `#b896b8` · pink `#d39aa6` · yellow `#d8c37a` · turquoise `#86b8a0` · green_alt `#8aa6c1` |
| diff/shadow | diff_add `#26301f` · diff_del `#3a2420` · shadow `#000000` |
| cards | card `#211e1a` · card_raised `#26221d` · card_muted `#24201c` · card_edge `#3a342c` · alert_card `#2e211e` · alert_edge `#533530` |
| ginb | bg_ginb `#191c1a` · bar_ginb `#1f2621` · rule_ginb `#2f3d36` |

Measured contrast:

| Check | Black & Ruby | Warm Dusk |
|---|---|---|
| fg on bg | 10.71 | 10.8 |
| accent on bg | 3.46 (fails 4.5) | 7.53 |
| Every signal/spare hue on bg | — | ≥ 4.92 |
| dim on bg | — | ≥ 3.0 |

## Architecture / proposed approach

Swap the palette file, then let the drift test drive the work: it goes red on every Target still carrying Black & Ruby hex.

- A throwaway, uncommitted script in `$TMPDIR` rewrites old hex → new hex by Colour name. It preserves case and alpha suffixes, which keeps faith with the "reference, not generator" ADR.
- Hand edits cover what the test can't see: the picom GLSL, Neovim (moved to `mini.base16`) and prose.
- Then reload each tool on i3 and get Gin's visual OK.

## Step-by-step tasks

Shell setup, used by every task (run once per terminal):

```bash
export A=/home/thuan-aioz/tools/agent-d0tfile D=/home/thuan-aioz/tools/d0t_file
export TMPDIR=/home/thuan-aioz/.hermes/profiles/cindy/cache/scratch
export I3ENV='DISPLAY=:2 XAUTHORITY=/home/thuan-aioz/.Xauthority LD_LIBRARY_PATH=/home/thuan-aioz/.local/lib:/home/thuan-aioz/.local/opt/i3-tools/usr/lib:/home/thuan-aioz/.local/opt/i3-tools/usr/lib/x86_64-linux-gnu'
cd "$A"
```

### Task 0 — Baseline and pre-existing work (3 min)

1. Run `./init.sh`. Expected: it ends with `=== Verification Complete ===`, after the line `Ran 27 tests` and `OK`.
2. Run `git -C "$D" status --short configs/ starship.toml i3/` and `git status --short`. Write down the dirty files listed in "Current context". **Ask Gin**: should `D/starship.toml` and the `A/themes/cindy/REGISTRY.md` starship hunk be committed first as their own commit? See Open question 3.
   - If yes:

     ```bash
     git -C "$D" add starship.toml && git -C "$D" commit -m "feat(starship): cindy palette live prompt"
     git add themes/cindy/REGISTRY.md && git commit -m "docs(themes): list live starship as Target"
     ```

   - If no: leave them alone, and stage theme changes with `git add -p` in later commits.

### Task 1 — Safety tags + feature card (3 min)

1. Tag both repos and back up dunstrc:

   ```bash
   git tag theme-black-ruby && git -C "$D" tag theme-black-ruby
   cp -p /home/thuan-aioz/.config/dunst/dunstrc /home/thuan-aioz/.config/dunst/dunstrc.pre-warm-dusk
   git tag --list theme-black-ruby; git -C "$D" tag --list theme-black-ruby
   ```

   Expected: `theme-black-ruby` printed twice.
2. In `feature_list.json`, append after `feat-008`. Remember the comma after feat-008's closing `}`.

   ```json
   {
     "id": "feat-009",
     "name": "Warm Dusk palette rollout",
     "description": "Replace Black & Ruby hex with Warm Dusk (sketches/005-warm-dusk, picked by Gin 2026-11-22) in every Theme Registry Target; rename black-ruby.palette -> warm-dusk.palette; Neovim bearded -> mini.base16; comfort contrast test; installer: keep [palettes.cindy] starship, retire dangling links.",
     "dependencies": ["feat-008"],
     "status": "in-progress",
     "evidence": ""
   },
   {
     "id": "feat-010",
     "name": "Rename black-ruby identifiers",
     "description": "Rename leftover identifiers to warm-dusk: kitty black_ruby.conf, rofi black-ruby.rasi (+5 @imports), Hermes skins black-ruby-{cindy,ginb} (+profile config.yaml), starship [palettes.black_ruby], neofetch $ruby; update installer + tests.",
     "dependencies": ["feat-009"],
     "status": "not-started",
     "evidence": ""
   }
   ```

3. Check the JSON: `python3 -m json.tool feature_list.json >/dev/null && echo ok`. Expected: `ok`.

### Task 2 — RED: comfort contrast test (4 min)

Edit `tests/test_theme_cindy_palette.py`.

1. Add below the `palette()` function:

   ```python
   def contrast(a, b):
       """WCAG contrast ratio of two #rrggbb colours."""
       def lum(h):
           rgb = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
           rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
           return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
       hi, lo = sorted((lum(a), lum(b)), reverse=True)
       return (hi + 0.05) / (lo + 0.05)


   # Eye comfort: readable everywhere, but no glare (body text capped at 12:1).
   SIGNALS = ("accent", "err", "warn", "ok", "info", "yellow", "purple", "pink", "turquoise", "green_alt")
   COMFORT = (
       [("fg", "bg", 7.0, 12.0)]
       + [("fg", b, 7.0, 99) for b in ("bg_agent", "bg_ginb", "surface", "rule", "rule_ginb")]
       + [("sub", "bg", 4.5, 99), ("sub", "bar", 4.5, 99), ("dim", "bg", 3.0, 99)]
       + [(h, "bg", 4.5, 99) for h in SIGNALS]
   )
   ```

2. Add inside `ThemeCindyPaletteTest`:

   ```python
       def test_palette_is_comfortable(self):
           p = palette()
           for fg, bg, lo, hi in COMFORT:
               with self.subTest(pair=f"{fg} on {bg}"):
                   r = round(contrast(p[fg], p[bg]), 2)
                   self.assertGreaterEqual(r, lo, f"{fg} on {bg}")
                   self.assertLessEqual(r, hi, f"{fg} on {bg}")
   ```

3. Run `python3 -m unittest tests.test_theme_cindy_palette 2>&1 | tail -4`. Expected: `FAILED (failures=1)`, with `3.46 not greater than or equal to 4.5 : accent on bg` above it. Black & Ruby's ruby is too dim for comfort. Do not commit yet.

### Task 3 — Installer: protect the live starship, retire dangling links (TDD, 5 min)

Edit `tests/test_install_theme_cindy.py`.

1. Add these tests to `InstallThemeCindyTest`:

   ```python
       def test_install_leaves_cindy_starship_palette_alone(self):
           live = 'palette = "cindy"\n\n[palettes.cindy]\nfg = "#d6cbb8"\n'
           (self.home / "dotfiles/starship.toml").write_text(live)
           self.run_script()
           self.assertEqual((self.home / "dotfiles/starship.toml").read_text(), live)

       def test_install_retires_dangling_bearded_link(self):
           plugins = self.home / ".config/nvim/lua/plugins"
           (plugins / "bearded.lua").symlink_to(self.home / "gone/bearded.lua")
           self.run_script()
           self.assertFalse((plugins / "bearded.lua").is_symlink())
           self.assertEqual(len(list(plugins.glob("bearded.lua.pre-cindy.*"))), 1)
   ```

2. Run `python3 -m unittest tests.test_install_theme_cindy 2>&1 | tail -3`. Expected: `FAILED (failures=2)`.
3. Edit `scripts/install_theme_cindy.py`:
   - Replace the starship entry in `EDITS`:

     ```python
         (CFG / "starship.toml",
          lambda t: t if "[palettes.cindy]" in t else
          swap(sub_line(r"^palette = .*$", 'palette = "black_ruby"', t), "[palettes.solarized]", frag("starship-palette.toml"))),
     ```

   - Replace `RETIRE`:

     ```python
     RETIRE = [CFG / "nvim" / "lua" / "plugins" / "solarized.lua",
               CFG / "nvim" / "lua" / "plugins" / "bearded.lua"]
     ```

   - In `install()`, change `if p.exists():` to `if p.exists() or p.is_symlink():`. A dangling link reports `exists()` as False.
4. Run `python3 -m unittest tests.test_install_theme_cindy 2>&1 | tail -3`. Expected: `OK`.
5. Commit, staging only these two files:

   ```bash
   git add scripts/install_theme_cindy.py tests/test_install_theme_cindy.py
   git commit -m "fix(themes): installer keeps [palettes.cindy] starship, retires dangling links (feat-009)"
   ```

   The comfort test from Task 2 is still unstaged and red. That is intended.

### Task 4 — Swap the palette (3 min)

```bash
git show HEAD:themes/cindy/black-ruby.palette > "$TMPDIR/black-ruby.palette"
git mv themes/cindy/black-ruby.palette themes/cindy/warm-dusk.palette
{ printf '# Cindy Warm Dusk palette (sketches/005-warm-dusk, picked by Gin 2026-11-22).\n# Single source of truth for hex values; roles, variants and per-tool mappings\n# live in REGISTRY.md. Every Target listed there may use only these colours\n# (tests/test_theme_cindy_palette.py).\n'; grep -v '^#' sketches/005-warm-dusk/warm-dusk.palette; } > themes/cindy/warm-dusk.palette
sed -i 's#^PALETTE = THEME / "black-ruby.palette"#PALETTE = THEME / "warm-dusk.palette"#' tests/test_theme_cindy_palette.py
grep -c '=' themes/cindy/warm-dusk.palette
```

Expected: `35`.

Run `python3 -m unittest tests.test_theme_cindy_palette 2>&1 | tail -2`. Expected: `FAILED (failures=…)`. The comfort test now passes; the failures are `Stray Colours` subtests, one per Target. This red list is your to-do list.

### Task 5 — Throwaway hex rewriter (4 min)

Write `$TMPDIR/retheme.py`. Do **not** put it in the repo, because the ADR says no generators.

```python
#!/usr/bin/env python3
"""One-off: rewrite old-palette hex -> new-palette hex by Colour name.
Usage: retheme.py OLD.palette NEW.palette [--write] FILE...
Keeps case (#ABCDEF stays upper) and alpha suffix (#c62f52e6 -> #d9a05be6)."""
import re
import sys
from pathlib import Path


def load(path):
    out = {}
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip().lower()
    return out


args = sys.argv[1:]
old, new = load(args.pop(0)), load(args.pop(0))
write = "--write" in args
files = [a for a in args if a != "--write"]
assert list(old) == list(new), "Colour names/order differ"
MAP = {old[k][1:]: new[k][1:] for k in old}
HEX = re.compile(r"#([0-9a-fA-F]{6})((?:[0-9a-fA-F]{2})?)\b")


def rep(m):
    h, alpha = m.group(1), m.group(2)
    n = MAP.get(h.lower())
    if n is None:
        return m.group(0)
    if h == h.upper() and h != h.lower():
        n = n.upper()
    return "#" + n + alpha


total = 0
for f in files:
    p = Path(f)
    lines = p.read_text().splitlines(keepends=True)
    out, n = [], 0
    for i, line in enumerate(lines, 1):
        new_line = HEX.sub(rep, line)
        if new_line != line:
            n += 1
            print(f"{f}:{i}: {line.strip()}  ->  {new_line.strip()}")
        out.append(new_line)
    if write and n:
        p.write_text("".join(out))
    print(f"== {f}: {n} lines")
    total += n
print(f"TOTAL {total} lines {'written' if write else '(dry run)'}")
```

### Task 6 — Neovim: bearded → mini.base16 (TDD, 5 min)

1. **RED.** In `tests/test_install_theme_cindy.py`, change the `LINKS` entry `".config/nvim/lua/plugins/bearded.lua": "nvim/bearded.lua",` to `".config/nvim/lua/plugins/colorscheme.lua": "nvim/colorscheme.lua",`. Then:
   - Run `python3 -m unittest tests.test_install_theme_cindy 2>&1 | tail -2`. Expected: `FAILED`.
2. Create `themes/cindy/nvim/colorscheme.lua`:

   ```lua
   -- Cindy theme: Warm Dusk via mini.base16 (themes/cindy, installed by `make theme-cindy`).
   -- Palette: themes/cindy/warm-dusk.palette. Roles: themes/cindy/REGISTRY.md (Neovim).
   return {
     "nvim-mini/mini.nvim",
     lazy = false,
     priority = 1000,
     config = function()
       require("mini.base16").setup({
         palette = {
           base00 = "#1d1a17", -- bg
           base01 = "#2a2520", -- surface (statusline, folds)
           base02 = "#3b332a", -- rule (selection)
           base03 = "#807663", -- dim (comments)
           base04 = "#b3a894", -- sub
           base05 = "#d6cbb8", -- fg
           base06 = "#ebe2d2", -- fg_bright
           base07 = "#ebe2d2", -- fg_bright
           base08 = "#cf6b6b", -- err
           base09 = "#e3876a", -- warn
           base0A = "#d8c37a", -- yellow
           base0B = "#a3b371", -- ok (strings)
           base0C = "#86b8a0", -- turquoise
           base0D = "#8fb3b0", -- info (functions)
           base0E = "#b896b8", -- purple (keywords; accent stays focus-only)
           base0F = "#d39aa6", -- pink
         },
         use_cterm = true,
       })
       vim.g.colors_name = "cindy-warm-dusk"
     end,
   }
   ```

3. `git rm themes/cindy/nvim/bearded.lua`
4. In `scripts/install_theme_cindy.py` `LINKS`, replace the bearded line with:

   ```python
       (SRC / "nvim" / "colorscheme.lua", CFG / "nvim" / "lua" / "plugins" / "colorscheme.lua"),
   ```

5. In `themes/cindy/nvim/lualine.lua`, replace everything from `dependencies = …` through `local pill = p.ui.primaryalt` with:

   ```lua
     dependencies = { "nvim-tree/nvim-web-devicons" },
     config = function()
       -- Palette: themes/cindy/warm-dusk.palette (Roles: REGISTRY.md "Neovim")
       local c = {
         bar = "#26211c", -- bar
         dark = "#1d1a17", -- bg: text on filled pills
         fg = "#d6cbb8", -- fg
         dim = "#807663", -- dim
         accent = "#d9a05b", -- accent
         green = "#a3b371", -- ok
         purple = "#b896b8", -- purple
         red = "#cf6b6b", -- err
         yellow = "#d8c37a", -- yellow
         cyan = "#86b8a0", -- turquoise
       }
       local pill = "#2a2520" -- surface
   ```

   Also change line 1 to `-- Cindy theme: lualine pills on Warm Dusk (themes/cindy, \`make theme-cindy\`).`
6. Run `python3 -m unittest tests.test_install_theme_cindy 2>&1 | tail -2`. Expected: `OK`.

### Task 7 — Rewrite in-repo Targets (3 min)

```bash
F="themes/cindy/kitty.conf themes/cindy/herdr-theme.toml themes/cindy/starship-palette.toml themes/cindy/lazygit.yml themes/cindy/yazi-theme.toml themes/cindy/hermes-skin.yaml themes/cindy/hermes-skin-ginb.yaml tests/test_theme_cindy_palette.py tests/test_install_theme_cindy.py"
python3 "$TMPDIR/retheme.py" "$TMPDIR/black-ruby.palette" themes/cindy/warm-dusk.palette $F | tail -12
```

1. Read the dry-run lines. Each must be a colour swap only. `tests/test_install_theme_cindy.py` should change exactly the herdr line, `"#c62f52"` → `"#d9a05b"`. The fixture hexes (`#9eabac`, `#268bd3`, `#859900`) must **not** change.
2. Then apply: `python3 "$TMPDIR/retheme.py" "$TMPDIR/black-ruby.palette" themes/cindy/warm-dusk.palette --write $F | tail -1`. Expected: `TOTAL <n> lines written`.
3. Fix comment headers in those files: `sed -i 's/black-ruby\.palette/warm-dusk.palette/g; s/Bearded Black & Ruby/Warm Dusk/g; s/Black & Ruby/Warm Dusk/g' themes/cindy/*.toml themes/cindy/*.yml themes/cindy/*.yaml themes/cindy/kitty.conf`
4. Fix the leftover word "ruby" in comments by hand:
   - `grep -n -i ruby themes/cindy/*.toml themes/cindy/*.yaml themes/cindy/kitty.conf`
   - Change prose such as "ruby-tinted" → "warm-tinted" and "ruby keywords" → "purple keywords".
   - Leave the identifiers `black_ruby`, `black-ruby-cindy`, `black-ruby-ginb` and `palettes.black_ruby` as they are; that is feat-010.

### Task 8 — Rewrite d0t_file Targets (4 min)

```bash
G="$D/starship.toml $D/configs/herdr/config.toml $D/configs/polybar/config.ini $D/configs/polybar/scripts/i3-workspaces.py $D/configs/neofetch/config.conf $D/configs/rofi/colors/black-ruby.rasi $D/i3/config"
python3 "$TMPDIR/retheme.py" "$TMPDIR/black-ruby.palette" themes/cindy/warm-dusk.palette $G | grep -v '^/' 
python3 "$TMPDIR/retheme.py" "$TMPDIR/black-ruby.palette" themes/cindy/warm-dusk.palette $G | grep 'config.toml:'
```

1. For `herdr/config.toml`, every changed line number must lie between the `# >>> cindy theme` and `# <<< cindy theme` markers (lines 35–56 today). If a line outside them changes, drop that file from `$G` and edit the block by hand.
2. Apply with `--write` (same command plus `--write`).
3. Fix comments:

   ```bash
   sed -i 's/black-ruby\.palette/warm-dusk.palette/g; s/Cindy Black & Ruby/Cindy Warm Dusk/g; s/Black & Ruby/Warm Dusk/g' $G
   ```

4. Hand-fix the remaining prose:
   - `$D/configs/polybar/config.ini:5` → `;  Rule:    honey = focus/accent only; errors use err (#cf6b6b)`.
   - `$D/i3/config:20` → `# xborders: square corners (no radius). Cindy honey accent (#d9a05b) at ~90% opacity`.
   - `$D/configs/neofetch/config.conf:3,82`: "ruby" → "honey" in comments only; keep `ruby=` as the variable name.
5. Check i3: `env $I3ENV /home/thuan-aioz/.local/bin/i3 -C -c "$D/i3/config"; echo rc=$?`. Expected: `rc=0`.

### Task 9 — dunst + picom rail shader (4 min)

1. Run `python3 "$TMPDIR/retheme.py" "$TMPDIR/black-ruby.palette" themes/cindy/warm-dusk.palette --write /home/thuan-aioz/.config/dunst/dunstrc | tail -1`. Then fix comments: `sed -i 's/Black & Ruby/Warm Dusk/g; s/black-ruby\.palette/warm-dusk.palette/g' /home/thuan-aioz/.config/dunst/dunstrc`.
2. In `$D/configs/picom/dunst-rail.glsl`, replace the 5 `if/else if` lines (currently 31–35) with:

   ```glsl
       if      (near(b, vec3(0x2e, 0x21, 0x1e))) { rail = vec3(0xcf, 0x6b, 0x6b); w = 6.0; } // critical: alert_card -> err
       else if (near(b, vec3(0x2a, 0x25, 0x20)))   rail = vec3(0xd9, 0xa0, 0x5b);              // normal: surface -> accent
       else if (near(b, vec3(0x26, 0x22, 0x1d)))   rail = vec3(0x8f, 0xb3, 0xb0);              // slack: card_raised -> info
       else if (near(b, vec3(0x21, 0x1e, 0x1a)))   rail = vec3(0x5c, 0x54, 0x47);              // low: card -> ghost
       else if (near(b, vec3(0x24, 0x20, 0x1c)))   rail = vec3(0x5c, 0x54, 0x47);              // osd: card_muted -> ghost
   ```

3. Check that dunstrc backgrounds match the shader keys:

   ```bash
   grep -n 'background = ' /home/thuan-aioz/.config/dunst/dunstrc
   ```

   Expected: you see `#211e1a` (low), `#2a2520` (normal), `#2e211e` (critical), `#26221d` (slack) and `#24201c` (osd), and no other card backgrounds.

### Task 10 — Docs + Registry prose (5 min)

1. Run `sed -i 's/black-ruby\.palette/warm-dusk.palette/g' themes/cindy/REGISTRY.md RULES.md README.md GLOSSARY.md`.
2. Edit `themes/cindy/REGISTRY.md`:
   - **Line 3:** "for Gin's Black & Ruby look" → "for Gin's Warm Dusk look (low blue light, honey focus; picked from `sketches/005-warm-dusk`, 2026-11-22. Black & Ruby: git tag `theme-black-ruby`)".
   - **Rule 4:** "`accent` (ruby)" → "`accent` (honey)".
   - **Targets table:** add the row `| Neovim colorscheme | \`themes/cindy/nvim/colorscheme.lua\` | file |` after the lualine row.
   - **Worked Targets, picom rail paragraph:** keep the text and append "Warm Dusk keys: see `dunst-rail.glsl` comments."
   - **Neovim section:** replace with:

     > Colorscheme: `mini.base16` (`themes/cindy/nvim/colorscheme.lua`): base00 `bg`, 01 `surface`, 02 `rule`, 03 `dim`, 04 `sub`, 05 `fg`, 06/07 `fg_bright`, 08 `err`, 09 `warn`, 0A `yellow`, 0B `ok`, 0C `turquoise`, 0D `info`, 0E `purple`, 0F `pink`. lualine: section c on `bar`; b-section pill `surface`; mode pills normal `accent`, insert `ok`, visual `purple`, replace `err`, command `yellow`, terminal `turquoise`, pill text `bg`; inactive `dim` on `bar`; diff ok/yellow/err; LSP name `turquoise`.

3. `GLOSSARY.md:12`: "make up the Black & Ruby look (Bearded Black & Ruby plus Cindy's ruby-tinted additions)" → "make up the Warm Dusk look". On line 20: "`cindy` (ruby)" → "`cindy` (honey)".
4. `README.md` lines 38, 133, 136 and `Makefile:43`: "Black & Ruby" → "Warm Dusk".
5. Run `make -n help >/dev/null && echo ok`. Expected: `ok`.

### Task 11 — GREEN: full verification (3 min)

```bash
python3 -m unittest tests.test_theme_cindy_palette tests.test_install_theme_cindy 2>&1 | tail -3
./init.sh 2>&1 | tail -4
HOME=/home/thuan-aioz make theme-cindy-dry-run
grep -rn -iE '#(c62f52|e35535|111418|bec6d0)' "$A/themes" "$D/configs" "$D/i3/config" "$D/starship.toml" /home/thuan-aioz/.config/dunst/dunstrc | grep -v -e '\.bak' -e pre-cindy -e pre-warm-dusk
```

Expected:
1. `OK`.
2. `Ran 29 tests` / `OK` / `=== Verification Complete ===`.
3. The dry run shows only these lines:
   - `would retire …/plugins/bearded.lua -> bearded.lua.pre-cindy.<stamp>`
   - `would link …/plugins/colorscheme.lua -> …/themes/cindy/nvim/colorscheme.lua`
   - `ok` for everything else, **including `ok …/.config/starship.toml`**.
   - Starship must **not** say `would edit`.
4. The grep prints nothing.

If the drift test still lists a Stray Colour, it is a hex value that was never in Black & Ruby. Map it to the nearest Role from REGISTRY.md and edit it by hand. Never add new Colours to the palette.

### Task 12 — Install + reload on i3 (5 min)

1. Run `HOME=/home/thuan-aioz make theme-cindy`. Expected: one `retire` line and one `link` line, then `ok` lines.
2. Check Neovim headless:

   ```bash
   HOME=/home/thuan-aioz XDG_CONFIG_HOME=/home/thuan-aioz/.config XDG_DATA_HOME=/home/thuan-aioz/.local/share XDG_STATE_HOME=/home/thuan-aioz/.local/state nvim --headless "+lua io.write(vim.g.colors_name..' '..string.format('#%06x', vim.api.nvim_get_hl(0,{name='Normal'}).bg))" +qa
   ```

   - Expected: `cindy-warm-dusk #1d1a17`.
   - If it prints `vscode …`: LazyVim's `colorscheme = "vscode"` in `/home/thuan-aioz/.config/nvim/lua/plugins/vscode.lua` won. Add `CFG / "nvim" / "lua" / "plugins" / "vscode.lua"` to `RETIRE`, re-run the installer, and re-check.
3. Reload the running tools:

   ```bash
   herdr server reload-config
   kill -SIGUSR1 $(pgrep -x kitty)
   env $I3ENV /home/thuan-aioz/.local/bin/i3-msg reload
   pkill -x picom; sleep 1; env $I3ENV setsid -f picom -b
   dunstctl reload || pkill -x dunst
   env $I3ENV notify-send -u low "Warm Dusk" "low card"; env $I3ENV notify-send "Warm Dusk" "normal card"; env $I3ENV notify-send -u critical "Warm Dusk" "critical card"
   ```

   Expected:
   - `i3-msg reload` prints `[{"success":true}]`. Reload re-runs `exec_always`, which restarts polybar and xborders.
   - `pgrep -x picom` prints exactly one PID.
4. Ask Gin to open a new Hermes session (`hermes -p cindy` and `-p ginb`), plus nvim, yazi, lazygit and rofi (`$mod+d`). Gin gives the visual OK:
   - honey focus border;
   - warm cards with rails of the matching colour;
   - teal-green ginb pane.

### Task 13 — Commit + handoff (4 min)

1. Commit in agent-d0tfile:

   ```bash
   git add themes/cindy tests/test_theme_cindy_palette.py tests/test_install_theme_cindy.py scripts/install_theme_cindy.py RULES.md README.md GLOSSARY.md Makefile
   git commit -m "feat(themes): Warm Dusk palette replaces Black & Ruby; nvim mini.base16; comfort contrast test (feat-009)"
   ```

   If Task 0 said "no", use `git add -p themes/cindy/REGISTRY.md` and skip the starship hunk.
2. Commit in d0t_file:

   ```bash
   git -C "$D" add configs/polybar/config.ini configs/polybar/scripts/i3-workspaces.py configs/neofetch/config.conf configs/rofi/colors/black-ruby.rasi configs/picom/dunst-rail.glsl i3/config
   git -C "$D" add -p configs/herdr/config.toml   # accept ONLY hunks inside the cindy theme block
   git -C "$D" add -p starship.toml               # only if Task 0 committed the WIP first; else accept only [palettes.cindy] hex hunks
   git -C "$D" commit -m "feat(theme): Warm Dusk colours (agent-d0tfile feat-009)"
   ```

3. Update the bookkeeping files:
   - In `feature_list.json`, set feat-009 `status` to `done`. In `evidence`, put: the `./init.sh` result (29 tests OK), the dry-run lines, `i3 -C rc=0`, the nvim headless output, both commit SHAs, and "visual check: Gin ok".
   - In `progress.md`, update Current State, Last Updated and What's Next (feat-010).
   - In `session-handoff.md`, record the restart steps and rollback.
   - Commit: `git commit -am "chore: feat-009 evidence"`.
4. Run `./init.sh` once more. Expected: `=== Verification Complete ===`.
5. Do **not** push. `git push` needs Gin's approval.

## Tests / validation summary

| Check | Command | Expected |
|---|---|---|
| Comfort contrast | `python3 -m unittest tests.test_theme_cindy_palette` | red on Black & Ruby (accent 3.46) → green on Warm Dusk |
| Drift | same | red after palette swap → green after Tasks 7–9 |
| Installer | `python3 -m unittest tests.test_install_theme_cindy` | 2 new tests red → green; LINKS change red → green |
| Full | `./init.sh` | 29 tests OK, Verification Complete |
| i3 config | `i3 -C -c $D/i3/config` | rc=0 |
| Installer dry-run | `HOME=/home/thuan-aioz make theme-cindy-dry-run` | starship `ok`; only bearded retire + colorscheme link |
| nvim | headless command (Task 12) | `cindy-warm-dusk #1d1a17` |
| Visual | Gin on i3 | OK |

## Rollback

```bash
git checkout theme-black-ruby -- themes tests scripts
git -C "$D" checkout theme-black-ruby -- configs i3 starship.toml
cp -p /home/thuan-aioz/.config/dunst/dunstrc.pre-warm-dusk /home/thuan-aioz/.config/dunst/dunstrc
HOME=/home/thuan-aioz make theme-cindy
```

Then repeat the reloads from Task 12.

## Risks, tradeoffs, open questions

- **Risks**
  - **Hue separation.** Warm Dusk's warm hues sit close together: `accent` honey, `warn` coral, `yellow`. Glance-level warn/attention cues are weaker than with Black & Ruby. If Gin finds them hard to tell apart, nudge `warn` toward red, in the palette only, and re-run the contrast test.
  - **mini.base16 uses `base08` (`err`) for identifiers/variables.** Expect more soft red in code than bearded showed. If that's too much, swap base08 ↔ base0F (`pink`) in `colorscheme.lua` and the REGISTRY Neovim line.
  - **`vscode.lua` may override the colorscheme.** The fallback is in Task 12 step 2.
  - **herdr live file.** The rewriter is whole-file; Task 8 step 1 guards edits outside the theme block.
  - **dunstrc is unversioned.** The only rollback is `dunstrc.pre-warm-dusk`.
  - **Mixed WIP in `D`.** `git add -p` is mandatory for `herdr/config.toml`. A wrong hunk choice commits unrelated keybindings.
- **Tradeoff.** Identifiers keep the name `black-ruby`, so file names lie until feat-010 lands. This was accepted to keep the change set testable and the installer and Hermes skin names stable.
- **Open questions for Gin**
  1. Replace (this plan) or keep Black & Ruby as a switchable second theme? Coexisting needs two palettes, a palette-per-Target drift test, and installer variants. It is roughly 3× the work.
  2. Is the scope all desktop and terminal Targets (this plan), or terminal tools only (skip Tasks 8 step 4, 9, and the i3/polybar/rofi/neofetch files)?
  3. May the pre-existing uncommitted `D/starship.toml` rewrite and the `A/themes/cindy/REGISTRY.md` starship hunk be committed first as their own commits (Task 0)?
