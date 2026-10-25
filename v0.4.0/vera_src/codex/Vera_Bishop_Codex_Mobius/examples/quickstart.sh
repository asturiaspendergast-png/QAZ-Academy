#!/usr/bin/env sh
set -eu

DATA_DIR="${1:-./vera-codex-data}"
python -m veracodex --home "$DATA_DIR" init
python -m veracodex --home "$DATA_DIR" inscribe \
  --kind project --scope vera-bishop --source "project note" \
  --verification user_stated --tag mobius --tag continuity \
  --content "A completed cycle must preserve its count, orientation, and prior result identifiers."
python -m veracodex --home "$DATA_DIR" recall "cycle orientation result identifiers"
python -m veracodex --home "$DATA_DIR" cycle "cycle orientation result identifiers"
python -m veracodex --home "$DATA_DIR" status
