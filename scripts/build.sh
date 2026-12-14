#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
bash scripts/install-theme.sh
bash scripts/install-zola.sh
.tools/zola build --base-url "${DOCS_BASE_URL:-https://venni00.github.io/static-domain-portfolio-docs/}"
