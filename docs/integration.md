# Using ai-kit in Claude and GitHub Copilot

Which route to pick:

| You use | Easiest route | Scope |
|---|---|---|
| Claude Code (terminal, desktop app **Code** tab, VS Code/JetBrains extension) | Install the ai-kit **plugin** | Every project, no copying |
| Claude, files only | Copy into `.claude/` | One project or `~/.claude/` |
| GitHub Copilot app, CLI or VS Code | Install the ai-kit **plugin** (marketplace) | Every project, no copying |
| GitHub Copilot, files only | Copy `copilot/.github` | One project, or `~/.copilot/` for all |

## Claude (Claude Code and the Claude desktop app)

### Option A: plugin (recommended)

The repo is its own plugin marketplace (`.claude-plugin/marketplace.json`). In a Claude Code session, including the desktop app's Code tab:

```
/plugin marketplace add eloriente/ai-kit
/plugin install ai-kit@ai-kit
```

Or from a shell:

```bash
claude plugin marketplace add eloriente/ai-kit
claude plugin install ai-kit@ai-kit
```

- The terminal, the desktop app's local sessions and the VS Code extension read the same settings, so one install covers all three.
- Everything is namespaced under the plugin name: skills run as `/ai-kit:commit-and-pr`, `/ai-kit:kanban-prioritizer`, and so on; agents appear as `ai-kit:code-reviewer`.
- The plugin ships `agents/` and `skills/` only. Claude Code does not load `rules/` or `CLAUDE.md` from a plugin, so copy those by hand if you want them (see the README's Installation section).
- No `version` is set in the manifest, so updates follow the repo's latest commit. See [Install and manage plugins](https://code.claude.com/docs/en/plugins/install.md) to update or remove it.

### Option B: copy files

Follow the README's Installation section: skills into `.claude/skills/`, agents into `.claude/agents/`, rules into `.claude/rules/`. Use `~/.claude/` instead of `<project>/.claude/` to have them in every project. Skills then run without the `ai-kit:` prefix.

## GitHub Copilot (app, CLI and VS Code)

`copilot/` holds the Copilot version of the kit (see the README for how it is generated). It comes in two forms: a plugin you install once, and plain files you copy.

### Option A: plugin (recommended)

The repo is also a Copilot plugin marketplace (`.github/plugin/marketplace.json`) that lists the `ai-kit` plugin (`copilot/plugin`, an Agent Plugins 1.0 plugin with the skills and agents). In the GitHub Copilot app:

1. Click **Customize** in the sidebar.
2. Open the marketplace settings control next to the marketplace dropdown and add the GitHub repository `eloriente/ai-kit`.
3. Find **ai-kit** on the Browse page and click **Install**.
4. Check **Customize → Installed** to enable or disable it later.

Copilot CLI: `copilot plugin marketplace add eloriente/ai-kit`, then install `ai-kit` from it (see the "Finding and installing plugins" page in GitHub's Copilot CLI docs for the exact command). VS Code: add the marketplace from Customize in the Chat panel.

- The plugin carries agents and skills only. Rules (`instructions/`) and `copilot-instructions.md` are per project, so copy those from `copilot/.github` (below).
- A project agent or skill with the same name as a plugin one wins over the plugin's, so a project copy silently hides it.
- Private repo or fork: whoever adds the marketplace needs read access and must be signed in to GitHub.

### Option B: copy files

### Per project

Copy `copilot/.github` into the repository you work on, as in the README. In the GitHub Copilot app, with that repository open:

- **Agents:** pick one from the agent picker in the prompt box, or type `/agent`.
- **Skills:** repository skills appear automatically under **Customize → Skills**.
- **Instructions:** `.github/instructions/*.instructions.md` and `.github/copilot-instructions.md` apply to sessions in that repository. Merge `copilot-instructions.md` into the project's own file if it already has one.

### For every project

- **Agents and skills:** copy `copilot/.github/agents/*` into `~/.copilot/agents/` and `copilot/.github/skills/*` into `~/.copilot/skills/` (personal skills and agents).
- **Global instructions:** in the app, open **Settings → Sessions** and paste the content you want into **App instructions**. Per-repository instructions are under **Settings → Repositories**.

Avoid keeping the same agent or skill both per project and in `~/.copilot/`: Copilot resolves duplicates by a fixed precedence order (first found wins), so pick one location per component.

### Check it worked

1. The agents (`code-reviewer`, `debugger`, ...) are in the agent picker.
2. The skills are listed under **Customize → Skills**.
3. Run `code-reviewer` on a small diff. It should stay read-only and return its fixed report format. The read-only guarantee relies on Copilot honouring the agent's `tools` list, so verify it once.

### Caveats

- The plugin route (Option A) has been installed and used in the GitHub Copilot app, with all skills and agents loading. Option B, the CLI and VS Code follow GitHub's docs but have not been run end to end.
- If agents don't show up after an update, click **Update** in Customize (or reinstall the plugin) and open a new session; Copilot silently skips agents whose frontmatter is invalid YAML.
- The Copilot app and custom agents in some IDEs are in preview, so menus and paths may change.
- Copilot Free has a limited monthly allowance, which is enough to try a few agents.
- Docs: [Customizing the GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app), [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration).
