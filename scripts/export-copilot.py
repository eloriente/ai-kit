#!/usr/bin/env python3
"""Export ai-kit to GitHub Copilot's layout (stdlib only, cross-platform).

    python3 scripts/export-copilot.py <target-project> [--only agents,skills,rules,base]
                                      [--dry-run] [--force] [--check]

Mapping (source -> target, relative to <target-project>):
    agents/<n>.md              -> .github/agents/<n>.agent.md        (drops `model: inherit`,
                                                                       points instruction-file
                                                                       references at Copilot's)
    skills/<n>/**              -> .github/skills/<n>/**              (copied as is: same SKILL.md format)
    rules/<n>.md               -> .github/instructions/<n>.instructions.md  (`paths:` -> `applyTo:`)
    CLAUDE.md                  -> .github/copilot-instructions.md    (only with `base`; see --only)

Existing files are never overwritten unless --force is given. The kit itself is not modified.
`base` is opt-in: it is not exported unless named in --only.

--check generates into a temp dir and compares with <target> (exit 1 on any difference, missing
or extra file under .github/{agents,skills,instructions}); it writes nothing. Used to keep the
committed copilot/ folder in sync:
    python3 scripts/export-copilot.py copilot --only agents,skills,rules,base --check
"""
import argparse
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PARTS = ["agents", "skills", "rules"]
ALL_PARTS = DEFAULT_PARTS + ["base"]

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


def generate(target, parts, force, dry, log):
    gh = target / ".github"

    if "agents" in parts:
        for f in sorted((ROOT / "agents").glob("*.md")):
            write(gh / "agents" / f"{f.stem}.agent.md", convert_agent(f.read_text(encoding="utf-8")), force, dry, log)
    if "skills" in parts:
        for d in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
            for f in sorted(p for p in d.rglob("*") if p.is_file()):
                dst = gh / "skills" / d.name / f.relative_to(d)
                if dst.exists() and not force:
                    log.append(f"skip   {dst} (exists; use --force)")
                    continue
                log.append(f"{'would copy' if dry else 'copy':<6} {dst}")
                if not dry:
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(f, dst)
    if "rules" in parts:
        for f in sorted((ROOT / "rules").glob("*.md")):
            write(gh / "instructions" / f"{f.stem}.instructions.md", convert_rule(f.read_text(encoding="utf-8")), force, dry, log)
    if "base" in parts:
        write(gh / "copilot-instructions.md", rewrite_refs((ROOT / "CLAUDE.md").read_text(encoding="utf-8")), force, dry, log)



def compare(fresh, current, parts):
    dirs = {"agents": ["agents"], "skills": ["skills"], "rules": ["instructions"], "base": []}
    scopes = [d for p in parts for d in dirs[p]]
    files = lambda base: {f.relative_to(base) for d in scopes for f in (base / d).rglob("*") if f.is_file()}
    if "base" in parts:
        files_extra = Path("copilot-instructions.md")
    want, have = files(fresh), files(current)
    if "base" in parts:
        want.add(files_extra)
        if (current / files_extra).exists():
            have.add(files_extra)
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
    bad = [p for p in parts if p not in ALL_PARTS]
    if bad:
        sys.exit(f"unknown part(s): {', '.join(bad)} (valid: {', '.join(ALL_PARTS)})")
    if not a.target.is_dir():
        sys.exit(f"target is not a directory: {a.target}")
    if a.check:
        with tempfile.TemporaryDirectory() as tmp:
            fresh = Path(tmp)
            generate(fresh, parts, True, False, [])
            sys.exit(compare(fresh / ".github", a.target / ".github", parts))
    log = []
    generate(a.target, parts, a.force, a.dry_run, log)
    print("\n".join(log))
    print(f"\n{len(log)} entries" + (" (dry run, nothing written)" if a.dry_run else ""))


if __name__ == "__main__":
    main()
