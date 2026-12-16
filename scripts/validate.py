#!/usr/bin/env python3
"""Validate every skill in this repo against the Agent Skills format and repo rules.

  python scripts/validate.py
Exit code 1 if anything fails. Runs in CI on every push and pull request.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors, warnings = [], []

# Token budget. Descriptions are loaded in every session; a SKILL.md body only when the
# skill triggers; references/ only when the skill sends the agent there.
DESC_SOFT_MAX = 400      # chars per description
WORDS_SOFT_MAX = 1000    # words per SKILL.md (frontmatter included)
WORDS_MAX = 1500
budgets = {"words": {}, "desc": 0}


def frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip("'\"")
    return out


def check_skill(skill_dir):
    rel = skill_dir.relative_to(ROOT)
    md = skill_dir / "SKILL.md"
    text = md.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if fm is None:
        errors.append(f"{rel}: missing YAML frontmatter")
        return
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        errors.append(f"{rel}: missing name")
    elif name != skill_dir.name:
        errors.append(f"{rel}: name '{name}' does not match folder '{skill_dir.name}'")
    elif len(name) > 64 or not NAME_RE.match(name):
        errors.append(f"{rel}: name must be lowercase-kebab-case, max 64 chars")
    if not desc:
        errors.append(f"{rel}: missing description")
    elif len(desc) > 1024:
        errors.append(f"{rel}: description is {len(desc)} chars (max 1024)")
    elif "<" in desc or ">" in desc:
        errors.append(f"{rel}: description must not contain angle brackets")
    elif not re.search(r"\buse (when|at|after|before|whenever|for)\b", desc, re.I):
        warnings.append(f"{rel}: description should say when to use the skill ('Use when ...')")
    if len(desc) > DESC_SOFT_MAX:
        warnings.append(f"{rel}: description is {len(desc)} chars; it is loaded in every session, "
                        f"aim for {DESC_SOFT_MAX} or less")
    lines = text.count("\n") + 1
    if lines > 500:
        errors.append(f"{rel}: SKILL.md is {lines} lines (max 500); move detail to references/")
    words = len(text.split())
    budgets["words"][skill_dir.name] = words
    budgets["desc"] += len(desc)
    if words > WORDS_MAX:
        errors.append(f"{rel}: SKILL.md is {words} words (max {WORDS_MAX}); move detail to references/")
    elif words > WORDS_SOFT_MAX:
        warnings.append(f"{rel}: SKILL.md is {words} words (aim for {WORDS_SOFT_MAX} or less)")
    for ref in re.findall(r"`(references/[^`]+)`", text):
        if not (skill_dir / ref).exists():
            errors.append(f"{rel}: references missing file {ref}")
    ev = skill_dir / "evals" / "evals.json"
    if not ev.exists():
        errors.append(f"{rel}: missing evals/evals.json")
    else:
        try:
            data = json.loads(ev.read_text(encoding="utf-8"))
            if data.get("skill_name") != skill_dir.name:
                errors.append(f"{rel}: evals.json skill_name does not match")
            if len(data.get("evals", [])) < 3:
                warnings.append(f"{rel}: fewer than 3 evals")
        except json.JSONDecodeError as e:
            errors.append(f"{rel}: evals.json is not valid JSON ({e})")


def main():
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    seen = set()
    agents = []
    for p in market["plugins"]:
        pdir = (ROOT / p["source"]).resolve()
        pj = pdir / ".claude-plugin" / "plugin.json"
        if not pj.exists():
            errors.append(f"{p['name']}: missing .claude-plugin/plugin.json")
            continue
        if json.loads(pj.read_text(encoding="utf-8")).get("name") != p["name"]:
            errors.append(f"{p['name']}: plugin.json name differs from marketplace.json")
        skills = sorted((pdir / "skills").glob("*/SKILL.md"))
        if not skills:
            errors.append(f"{p['name']}: has no skills")
        for s in skills:
            if s.parent.name in seen:
                errors.append(f"duplicate skill name across plugins: {s.parent.name}")
            seen.add(s.parent.name)
            check_skill(s.parent)
        for a in sorted((pdir / "agents").glob("*.md")):
            fm = frontmatter(a.read_text(encoding="utf-8"))
            rel = a.relative_to(ROOT)
            if fm is None or not fm.get("description"):
                errors.append(f"{rel}: agent needs frontmatter with name and description")
            elif fm.get("name") != a.stem:
                errors.append(f"{rel}: agent name '{fm.get('name')}' does not match file name")
            agents.append(a.stem)

    up = json.loads((ROOT / "external-skills" / "skills.json").read_text(encoding="utf-8"))
    profiles = up.get("profiles", {})
    if "core" not in profiles:
        errors.append("external-skills/skills.json: profiles must include 'core'")
    for e in up["skills"]:
        if e["skill"] in seen:
            errors.append(f"upstream skill '{e['skill']}' clashes with an Aaron Intelligence skill name")
        if e.get("profile") not in profiles:
            errors.append(f"upstream skill '{e['skill']}': profile '{e.get('profile')}' is not in profiles")

    # The skill map is how the router avoids confusion: every skill must be on it.
    smap = ROOT / "plugins/aaeyron-core/skills/aaeyron-start/references/skill-map.md"
    if not smap.exists():
        errors.append("missing aaeyron-start/references/skill-map.md")
    else:
        mapped = set(re.findall(r"`/?([a-z0-9-]+)`", smap.read_text(encoding="utf-8")))
        for name in sorted(seen | {e["skill"] for e in up["skills"]}):
            if name not in mapped:
                errors.append(f"skill-map.md does not mention '{name}'")
        for p in profiles:
            if p not in smap.read_text(encoding="utf-8"):
                warnings.append(f"skill-map.md does not mention profile '{p}'")

    if budgets["words"]:
        top = max(budgets["words"], key=budgets["words"].get)
        print(f"Token budget: descriptions {budgets['desc']} chars total (always loaded); "
              f"largest SKILL.md is {top} at {budgets['words'][top]} words")
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"\n{len(seen)} skills and {len(agents)} agents checked, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
