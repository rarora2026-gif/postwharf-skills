# PostWharf skills for Claude

| Skill | Ask Claude | What you get |
|---|---|---|
| [`next-week`](#next-week) | "Plan next week's posts" | Which of your posts worked, a week of new ones with a caption for each network, and all of it scheduled after one yes |

## What it needs

[PostWharf](https://postwharf.com) connected to Claude. PostWharf posts to every network you connect and keeps how each post did. The free plan is enough: 20 posts a month, no card. Plans are at [postwharf.com/pricing](https://postwharf.com/pricing).

**Claude app:** Customize, Connectors, **+**, search PostWharf, Connect.

**Claude Code:**

```bash
claude mcp add --transport http postwharf https://mcp.postwharf.com/mcp
```

Then type `/mcp`, pick **postwharf** and sign in.

## next-week

Reads the views, likes, comments, shares and saves your networks report for everything you posted through PostWharf, works out which subjects did better on each network and how sure that is, then writes and schedules the next seven days.

**Claude app:** download [next-week.zip](https://github.com/rarora2026-gif/postwharf-skills/raw/main/dist/next-week.zip), then Customize, Skills, **+**, Create skill, Upload a skill. "Code execution and file creation" must be on under Settings, Capabilities.

**Claude Code:**

```bash
mkdir -p ~/.claude/skills && curl -sL https://github.com/rarora2026-gif/postwharf-skills/archive/refs/heads/main.tar.gz | tar -xz -C ~/.claude/skills --strip-components=2 postwharf-skills-main/skills/next-week
```

Start a new session and type `/next-week`.

What to know before you run it:

- It only sees posts that went out through PostWharf. With none yet, it plans a first week that tries different subjects, and learns from that.
- You bring the videos and pictures. It tells you what to film for each post, and uses finished drafts you already have. PostWharf does not make or edit media.
- Nothing is scheduled until you say yes. A post still missing its file waits as a draft, and is scheduled when you send the file.
- It says how sure it is. Three posts that did well are an early sign, not a rule.

## What is in this repository

- `skills/next-week/SKILL.md`: the instructions Claude follows. `scripts/results.py` is the small Python script that compares your posts.
- `dist/next-week.zip`: the same skill, packed for the Claude apps. `bash build.sh` rebuilds it.
- [`TESTING.md`](TESTING.md): what the skill returned when it was run, and what that changed.

## License

MIT. The skill is free to use and change. PostWharf is a separate service with a free plan.
