#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
ref=6c0d798ee04deec471b441055fefd762b3b4519c
mkdir -p themes
if [ ! -d themes/tanuki/.git ]; then
  if [ -e themes/tanuki ]; then echo 'Existing non-Git theme directory; move it aside first.' >&2; exit 1; fi
  git init -q themes/tanuki
  git -C themes/tanuki remote add origin https://github.com/raskell-io/tanuki.git
fi
if ! git -C themes/tanuki diff --quiet || ! git -C themes/tanuki diff --cached --quiet; then
  echo 'Theme contains local changes; refusing to overwrite.' >&2; exit 1
fi
if ! git -C themes/tanuki cat-file -e "$ref^{commit}" 2>/dev/null; then
  git -C themes/tanuki fetch --depth 1 origin "$ref"
fi
git -C themes/tanuki checkout --detach "$ref"
test -f themes/tanuki/theme.toml
