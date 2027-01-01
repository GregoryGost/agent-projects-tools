"""Project named world points through one registered, rectified pinhole camera."""

import json
import math
import sys


def unique_keys(items):
    obj = dict(items)
    if len(obj) != len(items):
        raise ValueError("duplicate JSON field")
    return obj


def fields(obj, names):
    if not isinstance(obj, dict) or set(obj) != set(names.split()):
        raise ValueError(f"expected exactly {names}")


def label(value):
    if not isinstance(value, str) or not value or value.strip() != value:
        raise ValueError("expected a nonempty identifier without outer whitespace")
    return value


def number(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("expected a finite number")
    return float(value)


def vector(values, size):
    if not isinstance(values, list) or len(values) != size:
        raise ValueError(f"expected {size} coordinates")
    return [number(x) for x in values]


def dot(a, b):
    return math.fsum(x * y for x, y in zip(a, b))


def rotation(rows):
    if not isinstance(rows, list) or len(rows) != 3:
        raise ValueError("expected three rotation rows")
    matrix = [vector(row, 3) for row in rows]
    for i, row in enumerate(matrix):
        for j, other in enumerate(matrix):
            if abs(dot(row, other) - int(i == j)) > 1e-6:
                raise ValueError("rotation must be orthonormal")
    a, b, c = matrix
    cross = [a[1] * b[2] - a[2] * b[1],
             a[2] * b[0] - a[0] * b[2],
             a[0] * b[1] - a[1] * b[0]]
    if dot(cross, c) <= 0:
        raise ValueError("rotation must be right-handed")
    return matrix


def project(data):
    fields(data, "revision view grid units camera_revision camera landmarks")
    result = {k: label(data[k]) for k in ("revision", "view", "grid", "units", "camera_revision")}
    cam = data["camera"]
    fields(cam, "revision grid units projection pixels size R t fx fy cx cy")
    if cam["revision"] != result["camera_revision"] or cam["grid"] != result["grid"]:
        raise ValueError("stale camera or mismatched image grid")
    if cam["units"] != result["units"]:
        raise ValueError("translation and landmarks need the same units")
    if cam["projection"] != "rectified-pinhole" or cam["pixels"] not in ("center-0", "center-0.5"):
        raise ValueError("unsupported camera or pixel convention")
    size = vector(cam["size"], 2)
    if any(type(n) is not int or n <= 0 for n in cam["size"]):
        raise ValueError("expected positive integer width and height")
    start = -0.5 if cam["pixels"] == "center-0" else 0.0

    def inside(point):
        return all(start <= u < start + extent for u, extent in zip(point, size))

    rows, translation = rotation(cam["R"]), vector(cam["t"], 3)
    fx, fy, cx, cy = (number(cam[k]) for k in ("fx", "fy", "cx", "cy"))
    if fx <= 0 or fy <= 0:
        raise ValueError("focal lengths must be positive")
    if not isinstance(data["landmarks"], list) or not data["landmarks"]:
        raise ValueError("expected a nonempty landmark array")

    seen, pairs, skipped = set(), [], []
    for item in data["landmarks"]:
        fields(item, "id group xyz observed visibility")
        name, group = label(item["id"]), item["group"]
        if name in seen or group not in ("fit", "check"):
            raise ValueError("duplicate landmark or invalid group")
        seen.add(name)
        if item["visibility"] not in ("visible", "occluded", "unknown"):
            raise ValueError("invalid visibility")
        observed = None if item["observed"] is None else vector(item["observed"], 2)
        point = vector(item["xyz"], 3)
        x, y, z = (number(dot(row, point) + offset) for row, offset in zip(rows, translation))
        reasons = []
        if item["visibility"] != "visible":
            reasons.append(item["visibility"])
        if observed is None:
            reasons.append("missing_observation")
        elif not inside(observed):
            reasons.append("observation_outside")
        uv = None
        if z <= 0:
            reasons.append("nonpositive_depth")
        else:
            uv = [number(fx * (x / z) + cx), number(fy * (y / z) + cy)]
            if not inside(uv):
                reasons.append("projection_outside")
        if reasons:
            skipped.append(dict(id=name, group=group, reasons=reasons, depth=z, projected=uv))
        else:
            pairs.append(dict(view=result["view"], id=name, group=group, observed=observed, projected=uv))

    result.update(size=cam["size"], pixels=cam["pixels"], pairs=pairs or None, skipped=skipped)
    return result


if __name__ == "__main__":
    try:
        sys.stdin.reconfigure(encoding="utf-8-sig", errors="strict")
        sys.stdout.reconfigure(encoding="utf-8")
        report = project(json.load(sys.stdin, object_pairs_hook=unique_keys))
        print(json.dumps(report, allow_nan=False, indent=2))
        sys.exit(1 if report["skipped"] else 0)
    except (ValueError, OverflowError, TypeError, RecursionError) as exc:
        print(f"Invalid projection input: {exc}", file=sys.stderr)
        sys.exit(2)
