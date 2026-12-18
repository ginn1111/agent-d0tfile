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

sed -i 's/libary/library/' README.md
