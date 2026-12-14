---
name: changelog-writer
description: Write or update a CHANGELOG and release notes from the repo's real history (commits, merged PRs, tags), grouped by type and written for the reader. Use when preparing a release, when asked for "release notes", "changelog" or "what changed since vX", or to fix an existing changelog. Proposes the text and edits only the changelog file; never tags, commits or pushes.
---

# changelog-writer

Turn git history into a changelog people actually read. Evidence from history, wording for the reader.

## Principles
- **Ground every entry in history.** Each line traces to a commit, PR or diff. Never invent changes, versions, dates or issue links; unknown → omit or mark `TODO`.
- **Follow the repo.** Match the existing file (`CHANGELOG.md`, `HISTORY`, GitHub releases): format (e.g. Keep a Changelog), headings, version style, date format, link style, language. Don't impose a new format on an established one.
- **Write for users, not committers.** Describe the effect ("Fix crash when the cart is empty"), not the mechanics ("refactor cart.ts"). Drop noise: merge commits, formatting, CI tweaks, trivial refactors, unless the repo lists them.
- **Highlight what breaks.** Breaking changes and migrations go first, with what the reader must do.
- **Never change git state.** No tags, commits, pushes or releases. Allowed git: `log`, `tag --list`, `show`, `diff`, `status`. Edit only the changelog file, and only when asked to write it; otherwise print the text.

## Workflow
1. **Locate conventions**: find the changelog file and read its latest 2–3 entries; check `git tag --list --sort=-creatordate`, version in the manifest and any release tooling (changesets, release-please, semantic-release). If tooling generates the changelog, say so and don't hand-write over it.
2. **Define the range**: from the last tag or the changelog's latest version to `HEAD`, or the range the user gives. No tags → ask once, else use the changelog's last entry date.
3. **Collect**: `git log <range> --no-merges --format='%h %s%n%b'`; use PR numbers in subjects/merge commits for links when the repo does. Read diffs only when a message is unclear.
4. **Classify**: Conventional Commit types if the repo uses them, else by content. Map to the repo's headings; default Keep a Changelog: Added, Changed, Deprecated, Removed, Fixed, Security.
5. **Write entries**: one line each, imperative or the repo's tense, user-facing, with the PR/issue link only if it exists in history. Merge related commits into one entry.
6. **Suggest the version bump** from the changes (breaking → major, features → minor, fixes → patch) as a proposal; the user decides.
7. **Self-check**: no entry without a source commit; breaking changes first; dates and versions real; links resolve to existing refs.
8. **Output** the section to add (and, if asked, insert it under the latest heading or `Unreleased`).

## Default format
```
## [<version>] - <YYYY-MM-DD>
### Breaking changes
- <what changes and what to do>
### Added
- <entry>
### Changed
- <entry>
### Fixed
- <entry>
```
Omit empty groups. Use today's date from the environment only when the user confirms it's the release date.

## Report
Give the section, then one line each for: range used, suggested bump, entries dropped as noise, and open questions.
