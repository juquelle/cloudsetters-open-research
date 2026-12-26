"""Offline citation and consistency audit for structured research notes."""
import argparse
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit


def audit(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty JSON array")
    findings = []
    groups = {}
    for n, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"Row {n} must be an object")
        def field(key):
            value = row.get(key)
            return value.strip() if isinstance(value, str) else ""
        for key in ("metric", "period", "unit", "value", "publisher", "excerpt"):
            if not field(key):
                findings.append([n, "missing text", key])
        try:
            url = field("url")
            parts = urlsplit(url)
            if (parts.scheme != "https" or not parts.hostname or parts.username is not None
                    or any(c.isspace() for c in url) or parts.port == 0):
                raise ValueError
        except ValueError:
            findings.append([n, "check HTTPS citation"])
        try:
            if date.fromisoformat(field("accessed")).isoformat() != field("accessed"):
                raise ValueError
        except ValueError:
            findings.append([n, "invalid access date"])
        group = tuple(field(k) for k in ("metric", "period", "unit"))
        if all(group) and field("value"):
            groups.setdefault(group, {}).setdefault(field("value"), []).append(n)
    conflicts = [{"key": key, "values_by_row_number": values}
                 for key, values in groups.items() if len(values) > 1]
    return dict(records=rows, findings=findings, conflicts=conflicts,
                review_required=bool(findings or conflicts))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        report = audit(json.loads(args.input.read_text(encoding="utf8")))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    raise SystemExit(int(report["review_required"]))
