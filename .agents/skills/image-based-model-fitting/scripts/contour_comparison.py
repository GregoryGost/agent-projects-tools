"""Sample matched visible arcs in one pixel grid. No registration or pass threshold."""

import json
import math
import statistics
import sys
from typing import NamedTuple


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


class Segment(NamedTuple):
    a: tuple
    b: tuple
    length: float
    unit: tuple

    def at(self, s):
        return tuple(v + d * s for v, d in zip(self.a, self.unit))

    def distance(self, point):
        along = sum((x - v) * d for x, v, d in zip(point, self.a, self.unit))
        closest = self.a if along <= 0 else self.b if along >= self.length else self.at(along)
        return math.dist(point, closest)


def segments(curve, closed):
    if curve in ("unknown", "missing"):
        return None
    if not isinstance(curve, list) or len(curve) < (3 if closed else 2):
        raise ValueError("expected a polyline or an explicit gap")
    points = []
    for p in curve:
        if not isinstance(p, list) or len(p) != 2:
            raise ValueError("expected two pixel coordinates")
        points.append(tuple(number(x) for x in p))
    if points[0] == points[-1]:
        raise ValueError("use closed for a loop and omit the repeated endpoint")
    if closed:
        if len(set(points)) != len(points):
            raise ValueError("use distinct vertices for a closed boundary")
        x0, y0 = points[0]
        dx, dy = points[1][0] - x0, points[1][1] - y0
        if all(number(dx * (y - y0) - dy * (x - x0)) == 0 for x, y in points[2:]):
            raise ValueError("a closed boundary requires noncollinear vertices")
        points.append(points[0])
    result = []
    for a, b in zip(points, points[1:]):
        length = number(math.dist(a, b))
        if not length:
            raise ValueError("zero-length segment")
        unit = tuple((y - x) / length for x, y in zip(a, b))
        result.append(Segment(a, b, length, unit))
    return result


def directed(source, target, closed, step):
    length = math.fsum(edge.length for edge in source)
    count = max(3 if closed else 1, math.ceil(length / step))
    samples = count if closed else count + 1
    # Keep a dense scan or a mistaken subpixel step out of this small diagnostic.
    # Interior vertices can capture sharp peaks between even very close samples.
    extra = len(source) - 1
    if samples > 100_000 or (samples + extra) * len(target) > 5_000_000:
        raise ValueError("split the visible arcs or choose a coarser step")
    distances = []
    worst, location = -1.0, None
    edge_index, offset = 0, 0.0
    for i in range(samples):
        s = (i / count) * length
        while edge_index + 1 < len(source) and s > offset + source[edge_index].length:
            offset += source[edge_index].length
            edge_index += 1
        point = source[-1].b if i == count else source[edge_index].at(s - offset)
        distance = number(min(edge.distance(point) for edge in target))
        distances.append(distance)
        if distance > worst:
            worst, location = distance, point
    # Keep percentiles independent of vertex density. Distance to a set changes
    # by at most the distance travelled, also across the seam of a closed arc.
    spacing = length / count
    uniform_max = worst
    for edge in source[1:]:
        distance = number(min(other.distance(edge.a) for other in target))
        if distance > worst:
            worst, location = distance, edge.a
    distances.sort()
    return dict(length_px=length, samples=samples, spacing_px=spacing,
                uniform_max_px=uniform_max, upper_bound_px=max(worst, uniform_max + spacing / 2),
                median_px=statistics.median(distances),
                p95_px=distances[(95 * samples - 1) // 100],
                max_px=worst, at_px=location)


def vertex_errors(source, target):
    """Distances at source interior vertices for equal fractional arc length."""
    source_length = math.fsum(edge.length for edge in source)
    target_length = math.fsum(edge.length for edge in target)
    offset = position = 0.0
    j = 0
    for edge in source[:-1]:
        position += edge.length
        s = (position / source_length) * target_length
        while j + 1 < len(target) and s > offset + target[j].length:
            offset += target[j].length
            j += 1
        along = min(target[j].length, max(0.0, s - offset))
        yield number(math.dist(edge.b, target[j].at(along)))


def turn(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def inspect_path(edges, closed):
    # A common power-of-two denominator makes contact tests exact for the
    # parsed floats. No pixel tolerance or winding convention is assumed.
    points = [edge.a for edge in edges] + [edges[-1].b]
    scale = max(v.as_integer_ratio()[1] for point in points for v in point)

    def integer(v):
        numerator, denominator = v.as_integer_ratio()
        return numerator * (scale // denominator)

    p = [(integer(x), integer(y)) for x, y in points]
    n = len(edges)
    for i in range(n if closed else n - 1):
        j = (i + 1) % n
        a, b, c = p[i], p[i + 1], p[j + 1]
        if turn(a, b, c) == 0 and sum((x - y) * (z - y) for x, y, z in zip(a, b, c)) > 0:
            return dict(status="retrace", segments=[i, j])

    # A long arc can fit the directed-distance budget against a short one.
    # Keep its linear diagnostics even if the quadratic check is too large.
    if n * (n - 1) // 2 > 1_000_000:
        return dict(status="nonadjacent_unchecked")
    for i in range(n):
        a, b = p[i], p[i + 1]
        for j in range(i + 2, n):
            if closed and i == 0 and j == n - 1:
                continue
            c, d = p[j], p[j + 1]
            if any(max(x, y) < min(u, v) or max(u, v) < min(x, y)
                   for x, y, u, v in zip(a, b, c, d)):
                continue
            if turn(a, b, c) * turn(a, b, d) <= 0 and turn(c, d, a) * turn(c, d, b) <= 0:
                return dict(status="self_contact", segments=[i, j])
    return dict(status="simple")


def compare(data):
    fields(data, "revision projected_revision view observed_grid projected_grid step_px intervals")
    result = dict(revision=label(data["revision"]), view=label(data["view"]),
                  grid=label(data["observed_grid"]), step_px=number(data["step_px"]))
    if result["revision"] != data["projected_revision"] or result["grid"] != data["projected_grid"]:
        raise ValueError("stale projection or incompatible pixel grids")
    if result["step_px"] <= 0:
        raise ValueError("step_px must be positive")
    if not isinstance(data["intervals"], list) or not data["intervals"]:
        raise ValueError("expected a nonempty interval array")
    seen, pairs, gaps = set(), [], []
    for item in data["intervals"]:
        fields(item, "property side arc group closed observed projected")
        row = {key: label(item[key]) for key in ("property", "side", "arc")}
        identity = tuple(row.values())
        if identity in seen or item["group"] not in ("fit", "check"):
            raise ValueError("duplicate interval or invalid group")
        seen.add(identity)
        closed = item["closed"]
        if type(closed) is not bool:
            raise ValueError("closed must be boolean")
        row.update(group=item["group"], closed=closed)
        obs, pred = (segments(item[key], closed) for key in ("observed", "projected"))
        if obs is None or pred is None:
            row.update(observed="present" if obs else item["observed"],
                       projected="present" if pred else item["projected"])
            gaps.append(row)
            continue
        row["observed_to_projected"] = directed(obs, pred, closed, result["step_px"])
        row["projected_to_observed"] = directed(pred, obs, closed, result["step_px"])
        row["length_delta_px"] = (row["projected_to_observed"]["length_px"]
                                  - row["observed_to_projected"]["length_px"])
        row["observed_path"] = inspect_path(obs, closed)
        row["projected_path"] = inspect_path(pred, closed)
        if not closed:
            row["start_error_px"] = number(math.dist(obs[0].a, pred[0].a))
            row["end_error_px"] = number(math.dist(obs[-1].b, pred[-1].b))
            # Between consecutive knots of either arc the difference is
            # affine, so its norm reaches its maximum at an interval end.
            row["ordered_max_px"] = max(row["start_error_px"], row["end_error_px"],
                                        max(vertex_errors(obs, pred), default=0.0),
                                        max(vertex_errors(pred, obs), default=0.0))
        pairs.append(row)
    result.update(pairs=pairs or None, gaps=gaps)
    return result


if __name__ == "__main__":
    try:
        sys.stdin.reconfigure(encoding="utf-8-sig", errors="strict")
        sys.stdout.reconfigure(encoding="utf-8")
        report = compare(json.load(sys.stdin, object_pairs_hook=unique_keys))
        print(json.dumps(report, allow_nan=False, indent=2))
        sys.exit(1 if report["gaps"] else 0)
    except (ValueError, OverflowError, TypeError, RecursionError) as exc:
        print(f"Invalid contour input: {exc}", file=sys.stderr)
        sys.exit(2)
