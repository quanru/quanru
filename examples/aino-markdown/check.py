"""Read-only checks for the fictional Markdown fixtures. Python 3.9+."""
import argparse
import re
from pathlib import Path


def tasks(root, token):
    if not root.is_dir() or root.is_symlink():
        raise ValueError("Expected a sample folder")
    found = []
    for path in sorted(root.rglob("*.md")):
        if path.is_symlink() or not path.is_file():
            continue
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if re.match(r"^\s*[-*+] \[ \]\s+", line) and token in line.split():
                found.append((path.relative_to(root), n))
    return found


def calendar(args):
    old = tasks(args.before, args.token)
    new = tasks(args.after, args.token)
    for label, hits in [("before", old), ("after", new)]:
        print(label, len(hits), *(f"{p}:{n}" for p, n in hits))
    if len(old) != 1:
        return "ambiguous baseline", False
    if not new:
        return "no open match", False
    if len(new) > 1:
        return "multiple open matches", False
    return ("same file" if old[0][0] == new[0][0] else "different file"), True


def edit(args):
    a, b = [p.read_bytes() for p in (args.before, args.after)]
    if args.mode == "reject":
        return ("identical", True) if a == b else ("file changed", False)
    # The fixture has exactly two nonempty paragraphs and a blank separator.
    def parts(data):
        return re.split(rb"((?:\r?\n){2,})", data)

    x, y = parts(a), parts(b)
    if any(len(v) != 3 or not v[0].strip() or not v[2].strip() for v in (x, y)):
        return "expected two paragraphs", False
    if x[:2] != y[:2]:
        return "first paragraph or separator changed", False
    if x[2].strip() == y[2].strip():
        return "no substantive text change detected", False
    return "only second paragraph changed", True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["calendar", "accept", "reject"])
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--token", default="Q417")
    args = parser.parse_args()
    try:
        result, ok = calendar(args) if args.mode == "calendar" else edit(args)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(result)
    raise SystemExit(0 if ok else 1)
