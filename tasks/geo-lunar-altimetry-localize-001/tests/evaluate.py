#!/usr/bin/env python3
"""Deterministic binary verifier for geo-lunar-altimetry-localize-001."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

VALID_MOSAICS = {"mosaic_01.png", "mosaic_02.png"}
VALID_ROTS = {0, 90, 180, 270}


def load_json_strict(path: Path) -> tuple[object | None, str | None]:
    def reject_dups(pairs: list[tuple[str, object]]) -> dict[str, object]:
        out: dict[str, object] = {}
        seen_stripped: set[str] = set()
        for k, v in pairs:
            ks = k.strip()
            if k in out or ks in seen_stripped:
                raise ValueError(f"duplicate or whitespace-colliding JSON key: {k!r}")
            out[k] = v
            seen_stripped.add(ks)
        return out

    try:
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_dups), None
    except Exception as exc:
        return None, f"invalid JSON: {exc}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True, type=Path)
    parser.add_argument("--pred", required=True, type=Path)
    parser.add_argument("--reward", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    gt_raw = json.loads(args.gt.read_text(encoding="utf-8"))
    gt_patches = gt_raw["patches"]
    tol = float(gt_raw.get("center_tol_px", 12.0))
    expected_keys = set(gt_patches.keys())

    report = {
        "task": "vle/geo-lunar-altimetry-localize-001",
        "valid_format": False,
        "matched_patches": 0,
        "total_items": len(gt_patches),
        "max_center_err_px": None,
        "continuous_score": 0.0,
        "passed": False,
        "reward": 0,
        "error": None,
    }

    if not args.pred.exists():
        report["error"] = f"prediction file not found: {args.pred}"
    else:
        data, err = load_json_strict(args.pred)
        if err is not None:
            report["error"] = err
        elif not isinstance(data, dict) or set(data.keys()) != {"patches"}:
            report["error"] = "top-level JSON must be an object with exact key 'patches'"
        elif not isinstance(data["patches"], dict):
            report["error"] = "'patches' must be a JSON object"
        else:
            pred_patches = data["patches"]
            if set(pred_patches.keys()) != expected_keys:
                report["error"] = "patch keys do not match lola_01.png..lola_08.png"
            else:
                fmt_ok = True
                req_fields = {"mosaic", "center_x", "center_y", "clockwise_rotation_deg"}
                for pk, item in pred_patches.items():
                    if not isinstance(item, dict) or set(item.keys()) != req_fields:
                        report["error"] = f"{pk}: entry must have exact keys {sorted(req_fields)}"
                        fmt_ok = False
                        break
                    if item["mosaic"] not in VALID_MOSAICS:
                        report["error"] = f"{pk}: invalid mosaic {item['mosaic']!r}"
                        fmt_ok = False
                        break
                    cx, cy = item["center_x"], item["center_y"]
                    if isinstance(cx, bool) or isinstance(cy, bool) or not isinstance(cx, (int, float)) or not isinstance(cy, (int, float)):
                        report["error"] = f"{pk}: center_x and center_y must be finite numbers"
                        fmt_ok = False
                        break
                    if not (math.isfinite(float(cx)) and math.isfinite(float(cy))):
                        report["error"] = f"{pk}: center_x and center_y must be finite"
                        fmt_ok = False
                        break
                    rot = item["clockwise_rotation_deg"]
                    if isinstance(rot, bool) or not isinstance(rot, int) or rot not in VALID_ROTS:
                        report["error"] = f"{pk}: clockwise_rotation_deg must be int in {sorted(VALID_ROTS)}"
                        fmt_ok = False
                        break
                if fmt_ok:
                    report["valid_format"] = True
                    ok_cnt = 0
                    max_err = 0.0
                    for pk, g in gt_patches.items():
                        p = pred_patches[pk]
                        err_px = math.hypot(float(p["center_x"]) - float(g["center_x"]), float(p["center_y"]) - float(g["center_y"]))
                        if err_px > max_err:
                            max_err = err_px
                        if p["mosaic"] == g["mosaic"] and err_px <= tol and p["clockwise_rotation_deg"] == g["clockwise_rotation_deg"]:
                            ok_cnt += 1
                    report["matched_patches"] = ok_cnt
                    report["max_center_err_px"] = round(max_err, 4)
                    report["continuous_score"] = round(ok_cnt / len(gt_patches), 6)
                    report["passed"] = (ok_cnt == len(gt_patches))
                    report["reward"] = 1 if report["passed"] else 0

    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.reward.write_text(f"{report['reward']}\n", encoding="utf-8")
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
