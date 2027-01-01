"""Reconcile declared observation and model properties. No image or mesh inference."""

import json
import sys


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON field")
    return result


def require_fields(row, fields):
    if not isinstance(row, dict) or set(row) != fields:
        raise ValueError(f"expected exactly {sorted(fields)}")


def require_text(value, key):
    if not isinstance(value, str) or not value or value.strip() != value:
        raise ValueError(f"invalid {key}, expected nonempty text without outer whitespace")


def rows(data, name, fields):
    if not isinstance(data[name], list):
        raise ValueError(f"expected {name} array")
    for row in data[name]:
        require_fields(row, fields)
        for key, value in row.items():
            require_text(value, key)
        yield row


def inventory(data, name, fields):
    by_id = {}
    for row in rows(data, name, fields):
        key = row["id"]
        if key in by_id:
            raise ValueError(f"duplicate {name} ID {key}")
        by_id[key] = row
    return by_id


def source_ids(values):
    if not isinstance(values, list):
        raise ValueError("expected an array of original source IDs")
    for value in values:
        require_text(value, "source ID")
    if len(set(values)) != len(values):
        raise ValueError("duplicate source ID")
    return set(values)


def check_provenance(data, origins, observations, issues):
    """Optional leave-source-out check on flattened original acquisition IDs."""
    require_fields(data, {"fit_inputs", "origins"})
    require_fields(data["origins"], set(origins))
    used = source_ids(data["fit_inputs"])
    originals = used.copy()
    derived = set()
    inputs = {}
    for origin, ids in origins.items():
        record = data["origins"][origin]
        require_fields(record, {"kind", "sources"})
        if record["kind"] not in ("observed", "predicted", "virtual", "synthetic"):
            raise ValueError(f"invalid origin kind for {origin}")
        if record["kind"] != "observed":
            derived.add(origin)
        inputs[origin] = source_ids(record["sources"])
        if not inputs[origin]:
            raise ValueError(f"missing original sources for {origin}")
        originals.update(inputs[origin])
        if any(observations[key]["use"] == "fit" for key in ids):
            used.update(inputs[origin])

    # A known intermediate masquerading as a root can hide a shared input.
    # Check after reading all declarations, regardless of inventory order.
    aliases = originals & derived
    if aliases:
        raise ValueError(f"derived origins used as original source IDs: {sorted(aliases)}")

    # Include every fit first, even one on another property or without a link.
    blocked = set()
    for origin, ids in origins.items():
        if not any(observations[key]["use"] == "check" for key in ids):
            continue
        kind = data["origins"][origin]["kind"]
        if kind != "observed":
            issues.append(dict(issue="indirect_check", origin=origin, kind=kind))
            blocked.add(origin)
        shared = inputs[origin] & used
        if shared:
            issues.append(dict(issue="shared_fit_source", origin=origin, sources=sorted(shared)))
            blocked.add(origin)
    return blocked


def compare(data):
    fields = {"revision", "observations", "features", "links", "exceptions"}
    if isinstance(data, dict) and "provenance" in data:
        fields.add("provenance")
    require_fields(data, fields)
    revision = data["revision"]
    require_text(revision, "revision")
    observations = inventory(data, "observations", {"id", "property", "origin", "use"})
    features = inventory(data, "features", {"id", "property"})
    if not observations and not features:
        raise ValueError("empty review scope")

    issues = []
    unknown = []
    origins = {}
    for key, row in observations.items():
        use = row["use"]
        if use not in ("fit", "check", "unknown"):
            raise ValueError(f"invalid use for observation {key}")
        if use == "unknown":
            unknown.append(key)
        origins.setdefault(row["origin"], []).append(key)

    # One corner can constrain X and Y, but both share the same fit history.
    fitted_origins = set()
    for origin, ids in origins.items():
        uses = {observations[key]["use"] for key in ids}
        properties = {observations[key]["property"] for key in ids}
        if "fit" in uses:
            fitted_origins.add(origin)
        if len(properties) < len(ids) or {"fit", "check"} <= uses:
            issues.append({"issue": "reused_origin", "origin": origin, "observations": ids})

    excluded_checks = fitted_origins.copy()
    if "provenance" in data:
        excluded_checks.update(check_provenance(data["provenance"], origins, observations, issues))

    pairs = set()
    linked = {"observation": set(), "feature": set()}
    fitted, checked, confirmed = set(), set(), set()
    obscured = []
    for link in rows(data, "links", {"observation", "feature", "result", "revision"}):
        obs, feature = link["observation"], link["feature"]
        if obs not in observations or feature not in features:
            raise ValueError(f"unknown endpoint for link {obs}/{feature}")
        if (obs, feature) in pairs:
            raise ValueError(f"duplicate link {obs}/{feature}")
        if link["result"] not in ("match", "mismatch", "unresolved"):
            raise ValueError(f"invalid result for link {obs}/{feature}")
        pairs.add((obs, feature))
        linked["observation"].add(obs)
        linked["feature"].add(feature)
        source = observations[obs]
        if link["revision"] != revision:
            issues.append({"issue": "stale_link", **link})
        elif source["property"] != features[feature]["property"]:
            issues.append({"issue": "different_property", **link})
        elif source["use"] == "unknown":
            obscured.append(link)
        else:
            # A contradictory check still took place but cannot confirm the property.
            if source["use"] == "check" and source["origin"] not in excluded_checks:
                checked.add(feature)
                if link["result"] == "match":
                    confirmed.add(feature)
            if link["result"] != "match":
                issues.append({"issue": link["result"], **link})
            elif source["use"] == "fit":
                fitted.add(feature)

    # One view may hide a property that a separate section establishes.
    for link in obscured:
        if link["result"] != "unresolved" or link["feature"] not in confirmed:
            issues.append({"issue": "unverified_observation", **link})

    for feature in sorted(fitted - checked):
        issues.append({"issue": "fit_only", "feature": feature})

    sides = {"observation": observations, "feature": features}
    seen = set()
    exceptions = []
    fields = {"side", "id", "revision", "decision", "reason"}
    for row in rows(data, "exceptions", fields):
        side, key = row["side"], row["id"]
        if side not in sides or key not in sides[side]:
            raise ValueError(f"unknown exception target {side}/{key}")
        if (side, key) in seen or key in linked[side]:
            raise ValueError(f"duplicate or linked exception target {side}/{key}")
        seen.add((side, key))
        if row["revision"] != revision:
            issues.append({"issue": "stale_exception", **row})
        else:
            exceptions.append(row)

    for side, entries in sides.items():
        for key in entries:
            if key in linked[side] or (side, key) in seen:
                continue
            if side == "feature":
                issue = "unsupported_feature"
            elif observations[key]["use"] == "unknown":
                issue = "unverified_observation"
            else:
                issue = "unmatched_observation"
            issues.append({"issue": issue, side: key})

    return {"revision": revision, "issues": issues, "unknown_observations": unknown,
            "exceptions": exceptions}


if __name__ == "__main__":
    try:
        sys.stdin.reconfigure(encoding="utf-8-sig", errors="strict")
        sys.stdout.reconfigure(encoding="utf-8")
        report = compare(json.load(sys.stdin, object_pairs_hook=unique_keys))
        print(json.dumps(report, indent=2))
        sys.exit(1 if report["issues"] else 0)
    except (ValueError, RecursionError) as exc:
        print(f"Invalid coverage input: {exc}", file=sys.stderr)
        sys.exit(2)
