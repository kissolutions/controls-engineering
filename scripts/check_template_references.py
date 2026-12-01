#!/usr/bin/env python3
"""Fail when a current page, example or blank template points at an earlier PER or EDP template version."""
import re
import subprocess
import sys
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = {
    "PER": ("templates/project-engineering-register", "PROJECT_PER_v{}.xlsx", "REGISTRY GUIDE",
            [r"PROJECT_PER_v(\d+\.\d+)", r"(?:\bPER\b\)?) v(\d+\.\d+)"]),
    "EDP": ("templates/equipment-device-points", "Equipment_Device_Points_Template_v{}.xlsx", "TEMPLATE GUIDE",
            [r"Equipment_Device_Points_Template_v(\d+\.\d+)", r"(?:\bEDP|Device / Points) v(\d+\.\d+)"]),
}
# Dated or per-release records that name earlier versions on purpose.
HISTORY = re.compile(r"(^|/)CHANGELOG\.md$|_manifest\.json$|/tests/PER_v[\d.]+_QA\.md$|change-proposal-disposition-\d{4}-\d{2}-\d{2}\.md$")
TEXT = {".md", ".yaml", ".yml", ".json", ".py", ".html"}

def number(version):
    return tuple(int(part) for part in version.split("."))

def main():
    issues = []
    latest = {}
    for key, (folder, name, _, _) in TEMPLATES.items():
        pattern = re.compile(re.escape(name).replace(re.escape("{}"), r"(\d+\.\d+)") + "$")
        found = [m.group(1) for p in (ROOT / folder).iterdir() if (m := pattern.match(p.name))]
        latest[key] = max(found, key=number)
    files = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True, text=True).stdout.split("\0")
    for relative in files:
        path = ROOT / relative
        if path.suffix not in TEXT or HISTORY.search(relative) or not path.is_file():
            continue
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for key, (_, _, _, patterns) in TEMPLATES.items():
                for pattern in patterns:
                    for match in re.finditer(pattern, line):
                        if match.group(1) != latest[key]:
                            issues.append(f"{relative}:{line_number} names {key} v{match.group(1)}; current is v{latest[key]}")
    for key, (folder, name, guide, patterns) in TEMPLATES.items():
        current = latest[key]
        stem = name.format(current)[:-len(".xlsx")]
        example = ROOT / "templates/examples" / f"{stem}_EXAMPLE.xlsx"
        prefix = name.split("{}")[0]
        for other in sorted((ROOT / "templates/examples").glob(prefix + "*.xlsx")):
            if other != example:
                issues.append(f"templates/examples/{other.name} is not the current {key} v{current} example")
        for path in (ROOT / folder / name.format(current), example):
            if not path.is_file():
                issues.append(f"Missing {path.relative_to(ROOT)}")
                continue
            book = load_workbook(path, read_only=False)
            labels = [("title", book.properties.title), ("subject", book.properties.subject), (f"{guide}!A1", book[guide]["A1"].value)]
            for label, value in labels:
                for version in re.findall(r"\bv(\d+\.\d+)", str(value or "")):
                    if version != current:
                        issues.append(f"{path.name} {label} reads v{version}; file is v{current}")
            for row in book[guide].iter_rows():
                for cell in row:
                    for match in re.finditer(patterns[0], str(cell.value or "")):
                        if match.group(1) != current:
                            issues.append(f"{path.name} {guide}!{cell.coordinate} names {key} v{match.group(1)}")
    print("FAIL" if issues else "PASS", ", ".join(f"{key} v{value}" for key, value in latest.items()))
    for issue in issues:
        print("  -", issue)
    return int(bool(issues))

if __name__ == "__main__":
    sys.exit(main())
