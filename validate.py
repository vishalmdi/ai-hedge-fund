"""
validate.py — Lint all skill files in this repo.

Checks every <skill-name>/SKILL.md for:
  1. Valid YAML frontmatter with 'name' and 'description' fields
  2. 'name' value matches the directory name
  3. Required section: ## Data Sources
  4. Required section: ## Disclaimer
  5. Frontmatter not empty (name and description must be non-empty strings)

Usage:
  python3 validate.py          # check all skills
  python3 validate.py warren-buffett  # check one skill by directory name

Exit code 0 = all checks passed. Non-zero = one or more failures.
"""

import os
import sys
import re

REQUIRED_SECTIONS = ["## Data Sources", "## Disclaimer"]

SKIP_DIRS = {"references", ".github", "__pycache__", "examples"}


def parse_frontmatter(content):
    """Return (frontmatter_dict, body) or (None, content) if no frontmatter."""
    if not content.startswith("---"):
        return None, content
    end = content.find("\n---", 3)
    if end == -1:
        return None, content
    fm_text = content[3:end].strip()
    body = content[end + 4:].strip()
    fm = {}
    for line in fm_text.splitlines():
        if ":" in line:
            key, _, val = line.partition(":")
            fm[key.strip()] = val.strip()
    return fm, body


def check_skill(skill_dir, skill_name):
    path = os.path.join(skill_dir, "SKILL.md")
    errors = []

    if not os.path.isfile(path):
        return [f"  ✗ MISSING: {skill_name}/SKILL.md"]

    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    fm, body = parse_frontmatter(content)

    if fm is None:
        errors.append(f"  ✗ {skill_name}: No YAML frontmatter found")
    else:
        if not fm.get("name"):
            errors.append(f"  ✗ {skill_name}: frontmatter missing 'name' field")
        elif fm["name"] != skill_name:
            errors.append(
                f"  ✗ {skill_name}: frontmatter name '{fm['name']}' does not match directory name '{skill_name}'"
            )
        if not fm.get("description"):
            errors.append(f"  ✗ {skill_name}: frontmatter missing 'description' field")

    for section in REQUIRED_SECTIONS:
        if section not in content:
            errors.append(f"  ✗ {skill_name}: missing required section '{section}'")

    return errors


def main():
    repo_root = os.path.dirname(os.path.abspath(__file__))

    # Determine which skills to check
    if len(sys.argv) > 1:
        skill_names = sys.argv[1:]
    else:
        skill_names = sorted(
            d for d in os.listdir(repo_root)
            if os.path.isdir(os.path.join(repo_root, d))
            and not d.startswith(".")
            and d not in SKIP_DIRS
        )

    print(f"Validating {len(skill_names)} skill(s)...\n")

    all_errors = []
    for skill_name in skill_names:
        skill_dir = os.path.join(repo_root, skill_name)
        errors = check_skill(skill_dir, skill_name)
        if errors:
            all_errors.extend(errors)
        else:
            print(f"  ✓ {skill_name}")

    if all_errors:
        print(f"\n{len(all_errors)} error(s) found:\n")
        for e in all_errors:
            print(e)
        sys.exit(1)
    else:
        print(f"\nAll {len(skill_names)} skill(s) passed validation.")
        sys.exit(0)


if __name__ == "__main__":
    main()
