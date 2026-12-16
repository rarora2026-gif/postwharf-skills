# PostWharf for Claude

The PostWharf plugin for Claude, in [`claude-plugin/`](claude-plugin), and the `next-week` skill: publish and schedule social media posts from Claude, plan a week or a month of posts, and see what each network did with them.

| Skill | Ask Claude | What you get |
|---|---|---|
| [`publish-posts`](claude-plugin/skills/publish-posts/SKILL.md) | "Post this video to my Instagram and TikTok tonight at 7" | One post, shaped for each network, checked before it goes, and a link to each live post |
| [`plan-calendar`](claude-plugin/skills/plan-calendar/SKILL.md) | "Plan a month of posts, three a week" | The whole plan shown first, then queued in your workspace's time zone after one yes |
| [`delivery-receipts`](claude-plugin/skills/delivery-receipts/SKILL.md) | "Did anything fail to publish this week, and why?" | What went out, what is queued and what failed, in plain words with the fix, and how the posts did |
| [`connect-channels`](claude-plugin/skills/connect-channels/SKILL.md) | "Connect my LinkedIn" | A sign-in link you open yourself. Claude never asks for a password |
| [`next-week`](#next-week), added on its own | "Plan next week's posts" | Which of your posts worked, a week of new ones with a caption for each network, and all of it scheduled after one yes |

Nothing is posted until you say so. Claude shows you the text, the accounts and the time first.

## Install

**Claude Code:**

```
/plugin install postwharf --marketplace rarora2026-gif/postwharf-skills
```

On Claude Code older than 2.1.275, add the marketplace first:

```
/plugin marketplace add rarora2026-gif/postwharf-skills
/plugin install postwharf@postwharf
```

Then type `/mcp`, pick **postwharf** and sign in. You choose the PostWharf workspace on the sign-in page.

**Claude app:** Customize, Plugins, **Add**, Add marketplace, enter `rarora2026-gif/postwharf-skills`, then install **PostWharf**. Connect PostWharf under Customize, Connectors if it is not connected yet.

The skills start on their own when you ask for something they do. In Claude Code you can also call one by name, such as `/postwharf:plan-calendar`.

## What it needs

A [PostWharf](https://postwharf.com) account. PostWharf posts to every network you connect and keeps how each post did. The free plan is enough: 20 posts a month, no card. Plans are at [postwharf.com/pricing](https://postwharf.com/pricing).

The plugin brings PostWharf's server (`https://mcp.postwharf.com/mcp`) with it. To use only the server, without the skills:

```bash
claude mcp add --transport http postwharf https://mcp.postwharf.com/mcp
```

## Where your data goes

The skills send nothing anywhere but PostWharf's own server, `mcp.postwharf.com`, which you sign in to. PostWharf publishes each post to the networks you connected, and keeps your posts, their files and how each one did, as its [privacy policy](https://postwharf.com/privacy) describes. Deleting your PostWharf account deletes them.

`next-week` also writes its working files (`queue.json`, `posts.json`, `groups.json` and `next-week.md`) to the folder you run it in. Its script reads only those files and makes no network calls.

## next-week

Reads the views, likes, comments, shares and saves your networks report for everything you posted through PostWharf, works out which subjects did better on each network and how sure that is, then writes and schedules the next seven days.

It is added on its own rather than with the plugin, because it runs a small Python script to compare your posts. It uses the same PostWharf connection.

**Claude app:** download [next-week.zip](https://github.com/rarora2026-gif/postwharf-skills/releases/latest/download/next-week.zip), then Customize, Skills, **+**, Create skill, Upload a skill. "Code execution and file creation" must be on under Settings, Capabilities.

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

- `.claude-plugin/marketplace.json`: the marketplace Claude installs the plugin from.
- `claude-plugin/`: the plugin. Its `skills/` folder holds the instructions Claude follows, one folder per skill, and `references/connection-and-honesty.md` the rules every skill keeps.
- `skills/next-week/`: the `next-week` skill, and `scripts/results.py`, the small Python script it uses to compare your posts.
- `next-week.zip`, attached to each [release](https://github.com/rarora2026-gif/postwharf-skills/releases): `next-week` packed for the Claude app.
- [`TESTING.md`](TESTING.md): what `next-week` returned when it was run, and what that changed.

## License

MIT. The plugin and skills are free to use and change. PostWharf is a separate service with a free plan.
