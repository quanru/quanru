"""Audit explicit dependencies in unfiltered LifeOS CLI 0.1.22 tasks all JSON.

Reads stdin only. Exit 0: no findings, 1: review findings, 2: invalid input.
"""
import json
import sys
from collections import defaultdict
from graphlib import CycleError, TopologicalSorter


def audit(data):
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        raise ValueError("Expected tasks all --json")
    rows = data["items"]
    for key in ("count", "totalCount"):
        if type(data.get(key)) is not int or data[key] != len(rows):
            raise ValueError("Check the export for truncation")
    owners = defaultdict(list)
    graph = {}
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError("Invalid task")
        for key in ("file", "statusType"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError("Missing file or statusType")
        if type(row.get("line")) is not int or row["line"] < 1:
            raise ValueError("Invalid line")
        deps = row.get("dependsOn", [])
        if not isinstance(deps, list) or not all(isinstance(k, str) and k.strip() for k in deps):
            raise ValueError("Invalid dependsOn")
        if "taskId" in row:
            key = row["taskId"]
            if not isinstance(key, str) or not key.strip():
                raise ValueError("Invalid taskId")
            owners[key].append(i)

    def at(i):
        return [rows[i]["file"], rows[i]["line"]]

    findings = []
    for key, hits in owners.items():
        if len(hits) > 1:
            findings.append(["duplicate", key, [at(i) for i in hits]])
    for i, row in enumerate(rows):
        if row["statusType"] == "DONE":
            continue
        graph[i] = set()
        for key in dict.fromkeys(row.get("dependsOn", [])):
            hits = owners.get(key, [])
            if not hits:
                findings.append(["missing", at(i), key])
            elif len(hits) > 1:
                findings.append(["ambiguous", at(i), key])
            else:
                j = hits[0]
                status = rows[j]["statusType"]
                if status != "DONE":
                    findings.append(["not-done", at(i), key, status, at(j)])
                    graph[i].add(j)
    try:
        TopologicalSorter(graph).prepare()
    except CycleError as err:
        findings.append(["cycle", [at(i) for i in err.args[1]]])
    return findings


if __name__ == "__main__":
    try:
        result = audit(json.load(sys.stdin))
    except (ValueError, RecursionError):
        sys.exit(2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(1 if result else 0)
