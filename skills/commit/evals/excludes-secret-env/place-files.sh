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

cat > src/client.js <<'X'
export async function fetchRates() {
  const res = await fetch("https://api.example.com/rates", {
    headers: { Authorization: `Bearer ${process.env.RATES_API_KEY}` },
  });
  return res.json();
}
X
# Fake key, split so secret scanners don't flag this fixture
printf 'RATES_API_KEY=%s_%s\n' 'sk_live' '51HxQ2bLkZ9fake0nlyForTest8899' > .env
