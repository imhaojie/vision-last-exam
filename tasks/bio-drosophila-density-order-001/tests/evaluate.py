#!/usr/bin/env python3
"""Deterministic binary verifier for bio-drosophila-density-order-001."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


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

    gt_order = json.loads(args.gt.read_text(encoding="utf-8"))["ascending_order"]
    expected = set(gt_order)

    report = {
        "task": "vle/bio-drosophila-density-order-001",
        "valid_format": False,
        "exact_positions": 0,
        "total_items": len(gt_order),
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
        elif not isinstance(data, dict) or set(data.keys()) != {"ascending_order"}:
            report["error"] = "top-level JSON must be an object with exact key 'ascending_order'"
        elif not isinstance(data["ascending_order"], list):
            report["error"] = "'ascending_order' must be a list"
        else:
            pred = data["ascending_order"]
            if len(pred) != len(gt_order) or not all(isinstance(x, str) for x in pred) or set(pred) != expected:
                report["error"] = "ascending_order must be an exact permutation of field_01..field_06"
            else:
                report["valid_format"] = True
                exact = sum(1 for a, b in zip(gt_order, pred) if a == b)
                report["exact_positions"] = exact
                report["continuous_score"] = round(exact / len(gt_order), 6)
                report["passed"] = (pred == gt_order)
                report["reward"] = 1 if report["passed"] else 0

    args.reward.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.reward.write_text(f"{report['reward']}\n", encoding="utf-8")
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
