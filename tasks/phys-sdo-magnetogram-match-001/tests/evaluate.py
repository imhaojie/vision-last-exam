#!/usr/bin/env python3
"""Deterministic binary verifier for phys-sdo-magnetogram-match-001."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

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
        raw = path.read_text(encoding="utf-8")
        return json.loads(raw, object_pairs_hook=reject_dups), None
    except Exception as exc:
        return None, f"invalid JSON: {exc}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gt", required=True, type=Path)
    parser.add_argument("--pred", required=True, type=Path)
    parser.add_argument("--reward", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    gt = json.loads(args.gt.read_text(encoding="utf-8"))["matches"]
    expected_mags = set(gt.keys())
    expected_euvs = {v["euv"] for v in gt.values()}

    report = {
        "task": "vle/phys-sdo-magnetogram-match-001",
        "valid_format": False,
        "matched_pairs": 0,
        "matched_pair_and_rot": 0,
        "total_items": len(gt),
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
        elif not isinstance(data, dict) or set(data.keys()) != {"matches"}:
            report["error"] = "top-level JSON must be an object with exact key 'matches'"
        elif not isinstance(data["matches"], dict):
            report["error"] = "'matches' must be a JSON object"
        else:
            pred_matches = data["matches"]
            if set(pred_matches.keys()) != expected_mags:
                report["error"] = "magnetogram keys do not match expected set mag_01.png..mag_08.png"
            else:
                seen_euvs: set[str] = set()
                fmt_ok = True
                for m_key, item in pred_matches.items():
                    if not isinstance(item, dict) or set(item.keys()) != {"euv", "clockwise_rotation_deg"}:
                        report["error"] = f"{m_key}: entry must have exact keys 'euv' and 'clockwise_rotation_deg'"
                        fmt_ok = False
                        break
                    euv_val = item["euv"]
                    rot_val = item["clockwise_rotation_deg"]
                    if not isinstance(euv_val, str) or euv_val not in expected_euvs:
                        report["error"] = f"{m_key}: invalid euv identifier {euv_val!r}"
                        fmt_ok = False
                        break
                    if isinstance(rot_val, bool) or not isinstance(rot_val, int) or rot_val not in VALID_ROTS:
                        report["error"] = f"{m_key}: clockwise_rotation_deg must be int in {sorted(VALID_ROTS)}"
                        fmt_ok = False
                        break
                    seen_euvs.add(euv_val)
                if fmt_ok and seen_euvs != expected_euvs:
                    report["error"] = "predicted euv values do not form a 1-to-1 bijection"
                    fmt_ok = False
                if fmt_ok:
                    report["valid_format"] = True
                    p_ok = 0
                    pr_ok = 0
                    for m_key, g_item in gt.items():
                        p_item = pred_matches[m_key]
                        if p_item["euv"] == g_item["euv"]:
                            p_ok += 1
                            if p_item["clockwise_rotation_deg"] == g_item["clockwise_rotation_deg"]:
                                pr_ok += 1
                    report["matched_pairs"] = p_ok
                    report["matched_pair_and_rot"] = pr_ok
                    report["continuous_score"] = round(pr_ok / len(gt), 6)
                    report["passed"] = (pr_ok == len(gt))
                    report["reward"] = 1 if report["passed"] else 0

    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.reward.write_text(f"{report['reward']}\n", encoding="utf-8")
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
