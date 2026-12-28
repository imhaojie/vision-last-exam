#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat <<'EOF' > "$workspace/answer.json"
{
  "patches": {
    "lola_01.png": {
      "mosaic": "mosaic_02.png",
      "center_x": 300.0,
      "center_y": 720.0,
      "clockwise_rotation_deg": 0
    },
    "lola_02.png": {
      "mosaic": "mosaic_02.png",
      "center_x": 240.0,
      "center_y": 230.0,
      "clockwise_rotation_deg": 180
    },
    "lola_03.png": {
      "mosaic": "mosaic_01.png",
      "center_x": 780.0,
      "center_y": 760.0,
      "clockwise_rotation_deg": 0
    },
    "lola_04.png": {
      "mosaic": "mosaic_01.png",
      "center_x": 260.0,
      "center_y": 680.0,
      "clockwise_rotation_deg": 180
    },
    "lola_05.png": {
      "mosaic": "mosaic_01.png",
      "center_x": 210.0,
      "center_y": 220.0,
      "clockwise_rotation_deg": 270
    },
    "lola_06.png": {
      "mosaic": "mosaic_01.png",
      "center_x": 560.0,
      "center_y": 250.0,
      "clockwise_rotation_deg": 90
    },
    "lola_07.png": {
      "mosaic": "mosaic_02.png",
      "center_x": 740.0,
      "center_y": 750.0,
      "clockwise_rotation_deg": 90
    },
    "lola_08.png": {
      "mosaic": "mosaic_02.png",
      "center_x": 760.0,
      "center_y": 260.0,
      "clockwise_rotation_deg": 270
    }
  }
}
EOF
