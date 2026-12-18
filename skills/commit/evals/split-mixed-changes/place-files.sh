#!/usr/bin/env bash
# Builds a git repo with uncommitted changes in the current directory.
set -eu
git init -q -b main .
git config user.name "Test Dev"
git config user.email "testdev@example.com"
mkdir -p src
cat > README.md <<EOF
# calc

A tiny calculator libary.
EOF
cat > src/math.js <<EOF
export function add(a, b) { return a + b; }
export function divide(a, b) { return a * b; }
EOF
git add -A && git commit -q -m "chore: initial commit"

# bug fix
sed -i 's/return a \* b;/if (b === 0) throw new Error("division by zero");\n  return a \/ b;/' src/math.js
# new feature
cat > src/stats.js <<'X'
import { add } from "./math.js";
export function mean(xs) { return xs.reduce(add, 0) / xs.length; }
X
# docs
cat >> README.md <<'X'

## Usage

```js
import { mean } from "./src/stats.js";
mean([1, 2, 3]); // 2
```
X
