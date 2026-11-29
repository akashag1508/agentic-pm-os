# Use the skills in Claude

The skills work on their own inside Claude, without any of the Python. The Python agents add repeatable checks on top.

## Claude Code (terminal or desktop app)

Install the whole repo as a plugin:

```
/plugin marketplace add akashag1508/agentic-pm-os
```

Then run `/plugin`, open the agentic-pm-os marketplace and install the plugin. Or copy one skill folder into `~/.claude/skills/`. Then ask in plain words, for example "draft a Jira epic for bulk ticket assignment, scope is all customers". Claude loads the matching skill on its own.

### Idea Discovery Advisor commands (Claude Code)

The plugin adds six slash commands and three subagents for idea work:

| Command | What it runs |
|---|---|
| `/kill-test <idea>` | Quick Kill: 10 question test and a verdict card |
| `/evaluate <idea>` | Full evaluation with researcher, scorer and red team critic |
| `/hunt <space>` | Opportunity hunt from evidence harvest to ranked clusters |
| `/sweep <domains>` | Market sweep with scored sources and a watch list |
| `/prioritise <ideas>` | Ranking on one model and a 90 day gated plan |
| `/judge <decision>` | Judgment call with a stop-loss and a review date |

Fill `skills/idea-discovery-advisor/references/founder-context.md` first; founder fit is scored against it. For a working folder, copy `skills/idea-discovery-advisor/assets/workspace-template/`.

## Claude apps (chat and Cowork)

1. Run `make skills` to build one zip per skill in `dist/`.
2. Upload the zip under Settings, Capabilities, Skills.
3. Ask for the task. Attach your own source files; the skills never assume data you did not give.

## Example asks

| Ask | Skill |
|---|---|
| "What changed in our market since Monday?" | market-intelligence |
| "Turn these meeting notes into a story and two tasks" | jira-tickets |
| "Turn this customer brief into a PRD, ask me what's missing" | prd-writer |
| "Make this SOP into a flow slide" | deck-builder |
| "Tailor my resume for this job description and score it" | resume-builder |
| "Check this model before I present it" | data-modeling-standard |
| "Make this email sharper" | writing-standard |
| "Kill test this idea" or "what should I build next?" | idea-discovery-advisor |

## Other tools

The SKILL.md files are plain Markdown. Any assistant that accepts system instructions can use them as a prompt, and the Python agents run anywhere with Python 3.10 or newer.
