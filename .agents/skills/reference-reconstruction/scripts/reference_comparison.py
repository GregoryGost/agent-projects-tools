"""Summarize already matched image points. No camera estimation or pass threshold."""

import json
import math
import sys


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate observation field")
    return result


def point(row, field):
    values = row[field]
    if (not isinstance(values, list) or len(values) != 2 or
            any(type(n) not in (int, float) or not math.isfinite(n) for n in values)):
        raise ValueError(f"{field} needs two finite pixel coordinates")
    return values


def compare(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty array of point observations")
    views = {}
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"view", "id", "group", "observed", "projected"}:
            raise ValueError("expected view, id, group, observed and projected for each point")
        view, feature, group = row["view"], row["id"], row["group"]
        if not all(isinstance(s, str) and s.strip() == s and s for s in (view, feature)):
            raise ValueError("provide a view and feature ID without outer whitespace")
        if group not in ("fit", "check") or (view, feature) in seen:
            raise ValueError(f"invalid group or duplicate feature {view}/{feature}")
        seen.add((view, feature))
        x, y = point(row, "observed")
        u, v = point(row, "projected")
        error = math.hypot(u - x, v - y)
        if not math.isfinite(error):
            raise ValueError("nonfinite residual")
        points = views.setdefault(view, {"fit": [], "check": []})[group]
        points.append({"id": feature, "dx_px": u - x, "dy_px": v - y, "error_px": error})

    result = {}
    for view, groups in views.items():
        result[view] = {}
        for group, points in groups.items():
            n = len(points)
            errors = [p["error_px"] for p in points]
            result[view][group] = {
                "count": n,
                "rms_px": math.sqrt(math.fsum(e * e / n for e in errors)) if n else None,
                "max_px": max(errors, default=None),
                "points": points,
            }
    return result


if __name__ == "__main__":
    try:
        # Redirected streams may use a legacy code page even for UTF-8 input files.
        sys.stdin.reconfigure(encoding="utf-8-sig", errors="strict")
        sys.stdout.reconfigure(encoding="utf-8")
        print(json.dumps(compare(json.load(sys.stdin, object_pairs_hook=unique_keys)), allow_nan=False, indent=2))
    except (ValueError, KeyError, TypeError, OverflowError) as exc:
        sys.exit(f"Invalid comparison input: {exc}")
