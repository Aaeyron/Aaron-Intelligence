#!/usr/bin/env python3
"""Install the curated upstream skills ("the hands") that Aaron Intelligence routes to.

Works on Windows (PowerShell), macOS and Linux. Needs Python 3.8+ and git.

  python external-skills/install.py                  # install into ~/.claude/skills (all projects)
  python external-skills/install.py --profile web --project .   # core + web skills, this project only
  python external-skills/install.py --list-profiles  # show profiles and when to pick each
  python external-skills/install.py --project .      # install into ./.claude/skills (this project only)
  python external-skills/install.py --skip-optional  # leave out Expo, extra security and ML skills
  python external-skills/install.py --only grill-me frontend-design
  python external-skills/install.py --pin            # write the current commit SHAs into skills.json
  python external-skills/install.py --dry-run        # show what would happen

Skills are found by the `name:` in their SKILL.md, so upstream folder moves do not break it.
Third-party skills can run code: read each one before you use it.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MANIFEST = HERE / "skills.json"


def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def fetch(repo, ref, dest):
    """Shallow-fetch one ref (branch, tag or commit) of a GitHub repo into dest."""
    dest.mkdir(parents=True)
    run(["git", "init", "-q"], cwd=dest)
    run(["git", "remote", "add", "origin", f"https://github.com/{repo}.git"], cwd=dest)
    run(["git", "fetch", "-q", "--depth", "1", "origin", ref], cwd=dest)
    run(["git", "checkout", "-q", "FETCH_HEAD"], cwd=dest)
    return run(["git", "rev-parse", "HEAD"], cwd=dest)


def skill_name(skill_md):
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return None
    n = re.search(r"^name:\s*['\"]?([^'\"\n]+?)['\"]?\s*$", m.group(1), re.M)
    return n.group(1).strip() if n else None


def find_skill(root, name):
    hits = [p.parent for p in root.rglob("SKILL.md") if ".git" not in p.parts and skill_name(p) == name]
    if not hits:  # fall back to folder name
        hits = [p.parent for p in root.rglob("SKILL.md") if p.parent.name == name]
    return sorted(hits, key=lambda p: len(p.parts))[0] if hits else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", metavar="DIR", help="install into DIR/.claude/skills instead of ~/.claude/skills")
    ap.add_argument("--profile", nargs="+", metavar="NAME",
                    help="install only core plus these profiles (see --list-profiles)")
    ap.add_argument("--list-profiles", action="store_true")
    ap.add_argument("--skip-optional", action="store_true")
    ap.add_argument("--only", nargs="+", metavar="SKILL", help="install only these skill names")
    ap.add_argument("--pin", action="store_true", help="save fetched commit SHAs back into skills.json")
    ap.add_argument("--force", action="store_true", help="overwrite skills that are already installed")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    if shutil.which("git") is None:
        sys.exit("git is not installed or not on PATH.")

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    profiles = manifest.get("profiles", {})
    if a.list_profiles:
        for name, when in profiles.items():
            skills = [e["skill"] for e in manifest["skills"] if e.get("profile") == name]
            print(f"{name:10} {when}\n{'':10} -> {', '.join(skills)}")
        return 0
    wanted = None
    if a.profile:
        unknown = [p for p in a.profile if p not in profiles]
        if unknown:
            sys.exit(f"Unknown profile(s): {', '.join(unknown)}. Known: {', '.join(profiles)}")
        wanted = set(a.profile) | {"core"}
    entries = [e for e in manifest["skills"]
               if not (a.skip_optional and e.get("optional"))
               and (wanted is None or e.get("profile", "core") in wanted)
               and (not a.only or e["skill"] in a.only)]
    if wanted:
        print(f"Profiles: {', '.join(sorted(wanted))}")

    target = (Path(a.project).resolve() / ".claude" / "skills") if a.project else Path.home() / ".claude" / "skills"
    print(f"Target: {target}")
    if not a.dry_run:
        target.mkdir(parents=True, exist_ok=True)

    by_repo = {}
    for e in entries:
        by_repo.setdefault((e["repo"], e["ref"]), []).append(e)

    ok, failed, skipped = [], [], []
    with tempfile.TemporaryDirectory() as tmp:
        for i, ((repo, ref), group) in enumerate(by_repo.items()):
            print(f"\n{repo} @ {ref}")
            if a.dry_run:
                for e in group:
                    print(f"  would install {e['skill']}")
                continue
            src_root = Path(tmp) / f"r{i}"
            try:
                sha = fetch(repo, ref, src_root)
            except subprocess.CalledProcessError as err:
                print(f"  ! could not fetch: {(err.stderr or '').strip()[:200]}")
                failed += [e["skill"] for e in group]
                continue
            for e in group:
                src = find_skill(src_root, e["skill"])
                if src is None:
                    print(f"  ! {e['skill']}: not found in repo (renamed upstream?)")
                    failed.append(e["skill"])
                    continue
                if a.pin:  # pin what was fetched, even if the copy is skipped below
                    e["ref"] = sha
                dest = target / e["skill"]
                if dest.exists() and not a.force:
                    print(f"  = {e['skill']}: already installed (use --force to update)")
                    skipped.append(e["skill"])
                    continue
                if dest.exists():
                    shutil.rmtree(dest)
                shutil.copytree(src, dest, ignore=shutil.ignore_patterns(".git"))
                (dest / ".upstream").write_text(f"{repo}@{sha}\n", encoding="utf-8")
                print(f"  + {e['skill']}  ({sha[:7]})")
                ok.append(e["skill"])

    if a.pin and not a.dry_run:
        MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print("\nPinned commit SHAs written to skills.json")

    print(f"\nInstalled {len(ok)}, already present {len(skipped)}, failed {len(failed)}")
    if failed:
        print("Failed: " + ", ".join(failed))
        print("Check the skill name in that repo and update skills.json.")
    print("Restart your agent session so it picks up the new skills.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
