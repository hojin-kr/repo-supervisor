"""Check the declared dependencies and file claims of a proposed dispatch batch."""
import argparse
from collections import defaultdict
from graphlib import CycleError, TopologicalSorter
import json
from pathlib import Path, PurePosixPath, PureWindowsPath


def unique_fields(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate JSON field: {key}")
        obj[key] = value
    return obj


def read_rows(table):
    if not isinstance(table, list):
        raise ValueError("expected a JSON array of task rows")
    rows = {}
    for index, row in enumerate(table):
        if not isinstance(row, dict) or set(row) != {"id", "state", "depends_on", "write_scope"}:
            raise ValueError(f"row {index}: expected id, state, depends_on, and write_scope")
        task = row["id"]
        if not isinstance(task, str) or not task.strip() or task in rows:
            raise ValueError(f"row {index}: empty, non-string, or duplicate id")
        if row["state"] not in ("pending", "active", "verified"):
            raise ValueError(f"{task}: unknown state")
        for field in ("depends_on", "write_scope"):
            items = row[field]
            if not isinstance(items, list) or any(not isinstance(x, str) or not x.strip() for x in items):
                raise ValueError(f"{task}: {field} must list nonempty strings")
        for name in row["write_scope"]:
            path = PurePosixPath(name)
            if (not path.parts or str(path) != name or path.is_absolute() or ".." in path.parts
                    or PureWindowsPath(name).drive or any(c in name for c in "\\*?[]\0")):
                raise ValueError(f"{task}: write_scope requires canonical relative file names")
        rows[task] = row
    return rows


def check(table):
    rows = read_rows(table)
    issues = defaultdict(list)
    waiting = {}
    candidates = set()
    claims = defaultdict(set)
    graph = TopologicalSorter({task: row["depends_on"] for task, row in rows.items()})
    try:
        graph.prepare()
    except CycleError:
        # graphlib still yields every node whose prerequisites can be ordered.
        pass
    ordered = []
    while graph.is_active():
        batch = graph.get_ready()
        ordered.extend(batch)
        graph.done(*batch)

    # Process in dependency order so a stale "verified" label cannot release
    # consumers of a broken prerequisite. Unknown nodes are never verified.
    verified = set()
    for task in ordered:
        if task not in rows:
            continue
        row = rows[task]
        deps = set(row["depends_on"])
        missing = sorted(deps - rows.keys())
        unmet = sorted(deps - verified)
        if missing:
            issues[task].append("missing dependencies: " + ", ".join(missing))
        elif unmet:
            if row["state"] == "pending":
                waiting[task] = unmet
            else:
                issues[task].append("unverified dependencies: " + ", ".join(unmet))
        elif row["state"] == "verified":
            verified.add(task)
        elif row["state"] == "pending":
            candidates.add(task)

    for task in rows.keys() - set(ordered):
        issues[task].append("dependency cycle or depends on one")
    active = {task for task, row in rows.items() if row["state"] == "active"}
    for task in active | candidates:
        for name in rows[task]["write_scope"]:
            claims[name].add(task)
    for name, owners in sorted(claims.items()):
        if len(owners) > 1:
            for task in owners:
                issues[task].append(f"write conflict on {name}: " + ", ".join(sorted(owners)))
    return {
        "ready": sorted(candidates - issues.keys()),
        "active": sorted(active),
        "waiting": waiting,
        "issues": dict(issues),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.table.read_text(encoding="utf-8"), object_pairs_hook=unique_fields))
    except (OSError, ValueError) as error:
        parser.exit(2, f"invalid task table: {error}\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return int(bool(result["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())
