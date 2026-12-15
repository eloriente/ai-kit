#!/usr/bin/env python3
"""Export ai-kit to GitHub Copilot's formats (stdlib only, cross-platform).

    python3 scripts/export-copilot.py <target> [--only agents,skills,rules,base,plugin | all]
                                      [--dry-run] [--force] [--check]

Mapping (source -> <target>/...):
    agents/<n>.md    -> .github/agents/<n>.agent.md                 (drops `model: inherit`, points
                                                                     instruction-file references at Copilot's)
    skills/<n>/**    -> .github/skills/<n>/**                       (copied as is: same SKILL.md format)
    rules/<n>.md     -> .github/instructions/<n>.instructions.md    (`paths:` -> `applyTo:`)
    CLAUDE.md        -> .github/copilot-instructions.md             (`base`)
    all of the above -> plugin/  (`plugin`): an Agent Plugins 1.0 plugin
        plugin/plugin.json, plugin/skills/<n>/**, plugin/com.github.copilot/agents/<n>.agent.md

Default parts: agents, skills, rules. `base` and `plugin` are opt-in; `all` selects every part.
Existing files are never overwritten unless --force is given. The kit itself is not modified.

--check generates into a temp dir and compares with <target> (exit 1 on any difference, missing
or extra file in the exported parts); it writes nothing. Keeps the committed copilot/ in sync:
    python3 scripts/export-copilot.py copilot --only all --check
"""
import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PARTS = ["agents", "skills", "rules"]
ALL_PARTS = DEFAULT_PARTS + ["base", "plugin"]

# Where each part lands under <target>; used by --check to scope the comparison.
PART_PATHS = {
    "agents": ".github/agents",
    "skills": ".github/skills",
    "rules": ".github/instructions",
    "base": ".github/copilot-instructions.md",
    "plugin": "plugin",
}

PLUGIN_MANIFEST = {
    "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
    "name": "ai-kit",
    "description": "Portable agents and skills for everyday engineering work: code and back-end review, "
                   "debugging, refactoring, commits and PRs, postmortems, migrations and more.",
    "author": {"name": "eloriente"},
    "repository": "https://github.com/eloriente/ai-kit",
    "keywords": ["code-review", "backend", "agents", "skills"],
}

# Order matters: most specific first.
INSTRUCTION_REFS = [
    (r"`CLAUDE\.md`, `\.claude/rules/`", "`AGENTS.md`, `.github/copilot-instructions.md`, `.github/instructions/`"),
    (r"`CLAUDE\.md` and `\.claude/rules/`", "`AGENTS.md`, `.github/copilot-instructions.md` and `.github/instructions/`"),
    (r"root/nested `CLAUDE\.md`", "root/nested `AGENTS.md`"),
    (r"`CLAUDE\.md`/ADRs", "`AGENTS.md`/ADRs"),
    (r"`CLAUDE\.md`", "`AGENTS.md`/`.github/copilot-instructions.md`"),
]


def split_frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        raise ValueError("missing YAML frontmatter")
    return m.group(1), m.group(2)


def lint_frontmatter(path):
    """Copilot parses frontmatter as strict YAML; Claude Code tolerates more. Fail on an unquoted
    scalar that contains ': ' or ' #' (e.g. a description with a colon), which strict parsers reject."""
    fm, _ = split_frontmatter(path.read_text(encoding="utf-8"))
    for line in fm.splitlines():
        m = re.match(r"^[A-Za-z][\w-]*:\s+(?![\"'\[{|>&*!])(.+)$", line)
        if m and re.search(r":\s|\s#", m.group(1)):
            sys.exit(f"{path.relative_to(ROOT)}: invalid YAML (quote the value): {line[:80]}...")


def expand_braces(glob):
    """`a.{x,y}.*` -> [`a.x.*`, `a.y.*`] (applyTo is comma-separated, so braces can't stay)."""
    m = re.search(r"\{([^{}]*)\}", glob)
    if not m:
        return [glob]
    out = []
    for alt in m.group(1).split(","):
        out += expand_braces(glob[: m.start()] + alt + glob[m.end():])
    return out


def rewrite_refs(text):
    for pat, rep in INSTRUCTION_REFS:
        text = re.sub(pat, rep, text)
    return text


def convert_agent(text):
    fm, body = split_frontmatter(text)
    fm = re.sub(r"^model:\s*inherit\s*\n?", "", fm + "\n", flags=re.M).rstrip("\n")
    return f"---\n{fm}\n---\n{rewrite_refs(body)}"


def convert_rule(text):
    fm, body = split_frontmatter(text) if text.startswith("---\n") else ("", text)
    paths = re.findall(r"^\s*-\s*[\"']?(.+?)[\"']?\s*$", fm, re.M) if "paths:" in fm else []
    globs = [g for p in paths for g in expand_braces(p)] or ["**"]
    body = body.replace("no `paths` frontmatter", "`applyTo: '**'`")
    return f"---\napplyTo: '{','.join(globs)}'\n---\n{rewrite_refs(body)}"


def write(dst, content, force, dry, log):
    if dst.exists() and not force:
        log.append(f"skip   {dst} (exists; use --force)")
        return
    log.append(f"{'would write' if dry else 'write':<6} {dst}")
    if not dry:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(content, encoding="utf-8")


def copy_skills(dst_root, force, dry, log):
    for d in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
        for f in sorted(p for p in d.rglob("*") if p.is_file()):
            dst = dst_root / d.name / f.relative_to(d)
            if dst.exists() and not force:
                log.append(f"skip   {dst} (exists; use --force)")
                continue
            log.append(f"{'would copy' if dry else 'copy':<6} {dst}")
            if not dry:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(f, dst)


def write_agents(dst_root, force, dry, log):
    for f in sorted((ROOT / "agents").glob("*.md")):
        write(dst_root / f"{f.stem}.agent.md", convert_agent(f.read_text(encoding="utf-8")), force, dry, log)


def generate(target, parts, force, dry, log):
    for f in sorted((ROOT / "agents").glob("*.md")) + sorted((ROOT / "skills").glob("*/SKILL.md")):
        lint_frontmatter(f)
    gh = target / ".github"
    if "agents" in parts:
        write_agents(gh / "agents", force, dry, log)
    if "skills" in parts:
        copy_skills(gh / "skills", force, dry, log)
    if "rules" in parts:
        for f in sorted((ROOT / "rules").glob("*.md")):
            write(gh / "instructions" / f"{f.stem}.instructions.md", convert_rule(f.read_text(encoding="utf-8")), force, dry, log)
    if "base" in parts:
        write(gh / "copilot-instructions.md", rewrite_refs((ROOT / "CLAUDE.md").read_text(encoding="utf-8")), force, dry, log)
    if "plugin" in parts:
        pl = target / "plugin"
        write(pl / "plugin.json", json.dumps(PLUGIN_MANIFEST, indent=2) + "\n", force, dry, log)
        copy_skills(pl / "skills", force, dry, log)
        write_agents(pl / "com.github.copilot" / "agents", force, dry, log)


def compare(fresh, current, parts):
    def files(base):
        out = set()
        for p in parts:
            path = base / PART_PATHS[p]
            out |= {f.relative_to(base) for f in path.rglob("*") if f.is_file()} if path.is_dir() else (
                {path.relative_to(base)} if path.is_file() else set())
        return out

    want, have = files(fresh), files(current)
    problems = [f"missing  {f}" for f in sorted(want - have)] + [f"extra    {f}" for f in sorted(have - want)]
    problems += [f"differs  {f}" for f in sorted(want & have) if (fresh / f).read_bytes() != (current / f).read_bytes()]
    print("\n".join(problems) if problems else "in sync")
    return 1 if problems else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", type=Path)
    ap.add_argument("--only", default=",".join(DEFAULT_PARTS))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()

    parts = [p.strip() for p in a.only.split(",") if p.strip()]
    if parts == ["all"]:
        parts = list(ALL_PARTS)
    bad = [p for p in parts if p not in ALL_PARTS]
    if bad:
        sys.exit(f"unknown part(s): {', '.join(bad)} (valid: {', '.join(ALL_PARTS)})")
    if not a.target.is_dir():
        sys.exit(f"target is not a directory: {a.target}")
    if a.check:
        with tempfile.TemporaryDirectory() as tmp:
            fresh = Path(tmp)
            generate(fresh, parts, True, False, [])
            sys.exit(compare(fresh, a.target, parts))
    log = []
    generate(a.target, parts, a.force, a.dry_run, log)
    print("\n".join(log))
    print(f"\n{len(log)} entries" + (" (dry run, nothing written)" if a.dry_run else ""))


if __name__ == "__main__":
    main()
