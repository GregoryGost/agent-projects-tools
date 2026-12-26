"""Compare prepared linear dimensions in mm. Never interprets a CAD file or standard."""

from decimal import Decimal
import json
import sys


def quantity(row, name):
    value = row[name]
    if type(value) not in (int, Decimal) or not Decimal(value).is_finite():
        raise ValueError(f"{name} must be a finite JSON number")
    return Decimal(value)


def identifier(row, key):
    value = row[key]
    if not isinstance(value, str) or not value or value.strip() != value:
        raise ValueError(f"invalid {key}")
    return value


def compare(data):
    revision = identifier(data, "source_revision")
    source = data["dimensions_mm"]
    rows = data["annotations"]
    if not isinstance(source, dict) or not source or not isinstance(rows, list):
        raise ValueError("expected nonempty dimensions_mm map and annotations array")
    for feature in source:
        if not feature.strip() or feature.strip() != feature:
            raise ValueError("invalid source dimension ID")
        quantity(source, feature)
    seen, matched, results = set(), set(), []
    for row in rows:
        sheet, label, feature = (identifier(row, key) for key in ("sheet", "id", "feature"))
        if (sheet, label) in seen:
            raise ValueError(f"duplicate annotation {sheet}/{label}")
        seen.add((sheet, label))
        issues = []
        record = {"sheet": sheet, "id": label, "feature": feature, "issues": issues}
        if identifier(row, "source_revision") != revision:
            issues.append("stale_source")
        for field in ("geometry", "display"):
            limit = quantity(row, field + "_limit_mm")
            if limit < 0:
                raise ValueError("comparison limits must be nonnegative")
            measured = quantity(row, field + "_mm")
            if feature in source:
                delta = measured - quantity(source, feature)
                record[field + "_delta_mm"] = str(delta)
                if abs(delta) > limit:
                    issues.append(field + "_mismatch")
        if feature in source:
            matched.add(feature)
        else:
            issues.append("unknown_feature")
        results.append(record)
    return {"source_revision": revision, "unmatched_features": sorted(source.keys() - matched),
            "annotations": results}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key}")
        result[key] = value
    return result


if __name__ == "__main__":
    try:
        data = json.load(sys.stdin, object_pairs_hook=unique_keys, parse_float=Decimal)
        report = compare(data)
        print(json.dumps(report, indent=2))
        if report["unmatched_features"] or any(row["issues"] for row in report["annotations"]):
            sys.exit(1)
    except (ValueError, KeyError, TypeError, ArithmeticError, AttributeError) as exc:
        print(f"Invalid dimension input: {exc}", file=sys.stderr)
        sys.exit(2)
