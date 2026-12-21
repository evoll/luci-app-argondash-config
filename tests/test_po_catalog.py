#!/usr/bin/env python3
"""Check PO syntax, duplicate entries and coverage for literal JS labels."""

import ast
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PO_FILE = ROOT / "po/zh_Hans/argondash-config.po"
JS_FILE = ROOT / "htdocs/luci-static/resources/view/argondash-config.js"


def parse_catalog(text):
    entries = []
    current = None
    field = None

    def finish():
        nonlocal current
        if current is not None:
            entries.append(current)
            current = None

    for line_number, line in enumerate(text.splitlines(), 1):
        if line.startswith("msgid "):
            finish()
            current = {"msgid": ast.literal_eval(line[6:]), "msgstr": ""}
            field = "msgid"
        elif line.startswith("msgstr "):
            if current is None:
                raise ValueError(f"msgstr without msgid at line {line_number}")
            current["msgstr"] = ast.literal_eval(line[7:])
            field = "msgstr"
        elif line.startswith('"'):
            if current is None or field is None:
                raise ValueError(f"orphan continuation at line {line_number}")
            current[field] += ast.literal_eval(line)
        elif not line.strip():
            finish()
            field = None

    finish()
    return entries


def main():
    entries = parse_catalog(PO_FILE.read_text(encoding="utf-8"))
    msgids = [entry["msgid"] for entry in entries if entry["msgid"]]
    duplicates = sorted({msgid for msgid in msgids if msgids.count(msgid) > 1})
    if duplicates:
        raise SystemExit("duplicate PO msgid(s): " + ", ".join(duplicates))

    empty = [entry["msgid"] for entry in entries if entry["msgid"] and not entry["msgstr"]]
    if empty:
        raise SystemExit("empty Chinese translation(s): " + ", ".join(empty))

    source = JS_FILE.read_text(encoding="utf-8")
    literal_labels = {
        ast.literal_eval("'" + match.group(1) + "'")
        for match in re.finditer(r"_\('((?:\\.|[^'\\])*)'\)", source)
    }
    missing = sorted(literal_labels.difference(msgids))
    if missing:
        raise SystemExit("missing zh_Hans msgid(s): " + ", ".join(missing))

    print(f"zh_Hans catalog: {len(msgids)} entries valid; {len(literal_labels)} JS labels covered")


if __name__ == "__main__":
    main()
