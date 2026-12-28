#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "ascending_order": [
    "field_06",
    "field_04",
    "field_01",
    "field_02",
    "field_05",
    "field_03"
  ]
}
EOF
