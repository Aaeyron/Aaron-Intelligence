#!/usr/bin/env python3
"""One command to set up all of Aaron Intelligence.

  python setup.py                       # everything, for all your projects (~/.claude)
  python setup.py --project PATH        # everything, for one project only (PATH/.claude)
  python setup.py --agents-md PATH      # for Copilot, Cursor, Codex and other AGENTS.md assistants
  python setup.py --skip-external       # only my skills and agent, not the external skills
  python setup.py --profile web         # external skills: core plus these profiles only
  python setup.py --dry-run             # show what would happen
  python setup.py --uninstall           # remove what this script installed

To update later: git pull, then run the same command again.

What it installs:
  - every Aaron Intelligence skill (all plugins) into <target>/skills/
  - every agent (capstone-researcher) into <target>/agents/
  - the external skills, through external-skills/install.py (needs git)
Only folders this script created are ever replaced or removed; each one holds a
".aaron-intelligence" marker file. Not included: the scite connection (see README).
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MARKER = ".aaron-intelligence"
AGENTS_START = "<!-- aaron-intelligence:start -->"
AGENTS_END = "<!-- aaron-intelligence:end -->"
VENDOR_DIR = ".aaron-intelligence"


def version():
    v = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["metadata"]["version"]
    try:
        sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True,
                             text=True, check=True).stdout.strip()
        return f"{v} ({sha})"
    except (OSError, subprocess.CalledProcessError):
        return v


def own_skills():
    return sorted(p.parent for p in (ROOT / "plugins").glob("*/skills/*/SKILL.md"))


def own_agents():
    return sorted((ROOT / "plugins").glob("*/agents/*.md"))


def is_ours(path):
    if path.is_dir():
        return (path / MARKER).exists()
    return path.exists() and MARKER in path.read_text(encoding="utf-8", errors="replace")


def install_skill(src, dest_root, a, ver):
    dest = dest_root / src.name
    if dest.exists() and not is_ours(dest) and not a.force:
        print(f"  ! {src.name}: a different skill with this name is already there (use --force to replace)")
        return False
    print(f"  {'update' if dest.exists() else 'add':6} {src.name}")
    if not a.dry_run:
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(src, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        (dest / MARKER).write_text(f"Aaron Intelligence {ver}\n", encoding="utf-8")
    return True


def install_agent(src, dest_root, a, ver):
    dest = dest_root / src.name
    if dest.exists() and not is_ours(dest) and not a.force:
        print(f"  ! agent {src.stem}: a different agent with this name is already there (use --force)")
        return False
    print(f"  {'update' if dest.exists() else 'add':6} agent {src.stem}")
    if not a.dry_run:
        dest_root.mkdir(parents=True, exist_ok=True)
        dest.write_text(src.read_text(encoding="utf-8") + f"\n<!-- {MARKER} {ver} -->\n", encoding="utf-8")
    return True


def uninstall(target, a):
    removed = 0
    for d in sorted((target / "skills").glob("*")) if (target / "skills").exists() else []:
        if d.is_dir() and is_ours(d):
            print(f"  remove {d.name}")
            removed += 1
            if not a.dry_run:
                shutil.rmtree(d)
    for f in sorted((target / "agents").glob("*.md")) if (target / "agents").exists() else []:
        if is_ours(f):
            print(f"  remove agent {f.stem}")
            removed += 1
            if not a.dry_run:
                f.unlink()
    print(f"\nRemoved {removed} item(s). External skills stay; delete them from {target / 'skills'} if you want.")


def setup_agents_md(project, a, ver):
    """Copy the skills into PROJECT/.aaron-intelligence and add a section to PROJECT/AGENTS.md."""
    vendor = project / VENDOR_DIR
    print(f"Copying skills to {vendor}")
    if not a.dry_run:
        if vendor.exists():
            shutil.rmtree(vendor)
        shutil.copytree(ROOT / "plugins", vendor / "plugins", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        (vendor / MARKER).write_text(f"Aaron Intelligence {ver}\n", encoding="utf-8")

    ours = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    ours = ours.split("\n## Working on this repo itself")[0].rstrip()          # users don't need repo rules
    ours = ours.replace("plugins/", f"{VENDOR_DIR}/plugins/").replace("# AGENTS.md: ", "## Aaron Intelligence: ")
    block = f"{AGENTS_START}\n{ours}\n{AGENTS_END}\n"

    agents_md = project / "AGENTS.md"
    old = agents_md.read_text(encoding="utf-8") if agents_md.exists() else ""
    if AGENTS_START in old and AGENTS_END in old:
        new = old.split(AGENTS_START)[0] + block + old.split(AGENTS_END, 1)[1].lstrip("\n")
        what = "updated the Aaron Intelligence section in"
    else:
        new = (old.rstrip() + "\n\n" if old.strip() else "") + block
        what = "added an Aaron Intelligence section to" if old.strip() else "created"
    print(f"{what} {agents_md}")
    if not a.dry_run:
        agents_md.write_text(new, encoding="utf-8")
    print(f"\nDone. Commit {VENDOR_DIR}/ and AGENTS.md with your project, or add {VENDOR_DIR}/ to .gitignore.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    where = ap.add_mutually_exclusive_group()
    where.add_argument("--project", metavar="PATH", help="install for one project (PATH/.claude) instead of all projects")
    where.add_argument("--agents-md", metavar="PATH", help="set up a project for assistants that read AGENTS.md")
    ap.add_argument("--skip-external", action="store_true", help="do not install the external skills")
    ap.add_argument("--profile", nargs="+", metavar="NAME", help="external skills: core plus these profiles")
    ap.add_argument("--skip-optional", action="store_true", help="external skills: leave out optional ones")
    ap.add_argument("--force", action="store_true", help="replace same-named skills that this script did not install")
    ap.add_argument("--uninstall", action="store_true", help="remove the skills and agents this script installed")
    ap.add_argument("--dry-run", action="store_true", help="show what would happen, change nothing")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ver = version()
    print(f"Aaron Intelligence {ver}{'  (dry run)' if a.dry_run else ''}\n")

    if a.agents_md:
        project = Path(a.agents_md).resolve()
        if not project.is_dir():
            sys.exit(f"Not a folder: {project}")
        if a.uninstall:
            print(f"Remove {project / VENDOR_DIR} and the section between the aaron-intelligence markers in AGENTS.md.")
            return 0
        setup_agents_md(project, a, ver)
        return 0

    target = (Path(a.project).resolve() / ".claude") if a.project else Path.home() / ".claude"
    print(f"Target: {target}")
    if a.uninstall:
        uninstall(target, a)
        return 0

    print("\nAaron Intelligence skills:")
    skills_ok = sum(install_skill(s, target / "skills", a, ver) for s in own_skills())
    print("\nAgents:")
    agents_ok = sum(install_agent(f, target / "agents", a, ver) for f in own_agents())

    ext_ok = True
    if a.skip_external:
        print("\nExternal skills: skipped")
    else:
        print("\nExternal skills:")
        cmd = [sys.executable, str(ROOT / "external-skills" / "install.py")]
        if a.project:
            cmd += ["--project", str(Path(a.project).resolve())]
        if a.profile:
            cmd += ["--profile", *a.profile]
        for flag in ("skip_optional", "dry_run"):
            if getattr(a, flag):
                cmd.append("--" + flag.replace("_", "-"))
        ext_ok = subprocess.run(cmd).returncode == 0

    print(f"\nInstalled {skills_ok} of {len(own_skills())} skills and {agents_ok} of {len(own_agents())} agents.")
    if not ext_ok:
        print("Some external skills failed; run the command again, or see external-skills/install.py --help.")
    print("Restart your AI assistant so it loads them.")
    print("For the research skills, connect scite too (see README, 'Connect scite').")
    print("If you installed the Claude Code plugins too, remove one of the two copies to avoid duplicates.")
    return 0 if ext_ok else 1


if __name__ == "__main__":
    sys.exit(main())
