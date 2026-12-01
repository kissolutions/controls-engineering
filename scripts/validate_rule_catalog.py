#!/usr/bin/env python3
"""Check that every rule catalog file loads as YAML, without silent loss, and has the required fields."""
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
TEXT = ("id", "title", "applies_to", "evaluate", "finding", "severity", "evidence", "closure", "tier", "source")
LISTS = ("inputs", "stages")
SEVERITY = {"blocker", "major", "minor", "info"}
TIER = {"quick", "standard", "deep"}

class UniqueKeyLoader(yaml.SafeLoader):
    """SafeLoader that rejects a repeated mapping key instead of keeping the last one."""

def unique_mapping(loader, node, deep=False):
    seen = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=True)
        if key in seen:
            raise yaml.constructor.ConstructorError(None, None, f"duplicate key {key!r}", key_node.start_mark)
        seen.add(key)
    return yaml.SafeLoader.construct_mapping(loader, node, deep)

UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)

def truncations(text):
    """Unquoted values cut short because ' #' starts a YAML comment."""
    for token in yaml.scan(text):
        if isinstance(token, yaml.ScalarToken) and token.plain:
            rest = text[token.end_mark.index:].split("\n", 1)[0]
            if rest.lstrip().startswith("#"):
                yield (f"line {token.end_mark.line + 1}: text after '#' is dropped as a comment; "
                       "quote the value (or move the comment to its own line)")

def main(paths):
    issues, seen, stage_names, rules = [], {}, set(), []
    for path in paths:
        name = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
        try:
            text = path.read_text(encoding="utf-8")
            data = yaml.load(text, UniqueKeyLoader)
            issues += [f"{name} {message}" for message in truncations(text)]
        except (OSError, yaml.YAMLError) as exc:
            issues.append(f"{name} does not load: {exc}")
            continue
        if not isinstance(data, dict) or not isinstance(data.get("rules"), list) or not data["rules"]:
            issues.append(f"{name} has no list of rules")
            continue
        issues += [f"{name} missing '{key}'" for key in ("catalog", "version") if not data.get(key)]
        table = (data.get("decision_tables") or {}).get("DT-STAGE") or {}
        stage_names |= {row.get("stage") for row in table.get("rows", [])}
        for number, rule in enumerate(data["rules"], 1):
            if not isinstance(rule, dict):
                issues.append(f"{name} rule {number} is not a mapping")
                continue
            rules.append((name, rule))
    if not stage_names:
        issues.append("No DT-STAGE decision table found")
    for name, rule in rules:
        label = f"{name} {rule.get('id', '(no id)')}"
        issues += [f"{label}: '{key}' must be non-empty text" for key in TEXT
                   if not isinstance(rule.get(key), str) or not rule[key].strip()]
        issues += [f"{label}: '{key}' must be a non-empty list of text" for key in LISTS
                   if not isinstance(rule.get(key), list) or not rule[key]
                   or not all(isinstance(item, str) and item.strip() for item in rule[key])]
        if isinstance(rule.get("id"), str):
            if rule["id"] in seen:
                issues.append(f"{label}: id already used in {seen[rule['id']]}")
            seen[rule["id"]] = name
        if isinstance(rule.get("severity"), str) and rule["severity"] not in SEVERITY:
            issues.append(f"{label}: unknown severity '{rule['severity']}'")
        if isinstance(rule.get("tier"), str) and rule["tier"] not in TIER:
            issues.append(f"{label}: unknown tier '{rule['tier']}'")
        if stage_names and isinstance(rule.get("stages"), list):
            issues += [f"{label}: stage '{stage}' is not in DT-STAGE" for stage in rule["stages"]
                       if isinstance(stage, str) and stage not in stage_names]
        if isinstance(rule.get("source"), str) and not (ROOT / rule["source"]).is_file():
            issues.append(f"{label}: source page not found: {rule['source']}")
    print("FAIL" if issues else "PASS", len(paths), "rule files,", len(rules), "rules")
    for issue in issues:
        print("  -", issue)
    return int(bool(issues))

if __name__ == "__main__":
    given = [Path(p).resolve() for p in sys.argv[1:]]
    defaults = [ROOT / "docs/engineering-data/rule-catalog/framework-rules.yaml",
                *sorted(ROOT.glob("docs/org-standards/*/rules.yaml"))]
    sys.exit(main(given or defaults))
