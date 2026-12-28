#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "matches": {
    "mag_01.png": {
      "euv": "euv_06.png",
      "clockwise_rotation_deg": 0
    },
    "mag_02.png": {
      "euv": "euv_05.png",
      "clockwise_rotation_deg": 90
    },
    "mag_03.png": {
      "euv": "euv_02.png",
      "clockwise_rotation_deg": 90
    },
    "mag_04.png": {
      "euv": "euv_07.png",
      "clockwise_rotation_deg": 0
    },
    "mag_05.png": {
      "euv": "euv_01.png",
      "clockwise_rotation_deg": 0
    },
    "mag_06.png": {
      "euv": "euv_08.png",
      "clockwise_rotation_deg": 90
    },
    "mag_07.png": {
      "euv": "euv_04.png",
      "clockwise_rotation_deg": 270
    },
    "mag_08.png": {
      "euv": "euv_03.png",
      "clockwise_rotation_deg": 270
    }
  }
}
EOF
