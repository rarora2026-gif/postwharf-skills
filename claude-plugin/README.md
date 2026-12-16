# PostWharf for Claude

Publish and schedule social media posts from Claude, plan a week or a month of posts, and see what each network did with them. The plugin brings PostWharf's server, `https://mcp.postwharf.com/mcp`, and four skills:

| Skill | Ask Claude | What you get |
|---|---|---|
| [`publish-posts`](skills/publish-posts/SKILL.md) | "Post this video to my Instagram and TikTok tonight at 7" | One post, shaped for each network, checked before it goes, and a link to each live post |
| [`plan-calendar`](skills/plan-calendar/SKILL.md) | "Plan a month of posts, three a week" | The whole plan shown first, then queued in your workspace's time zone after one yes |
| [`delivery-receipts`](skills/delivery-receipts/SKILL.md) | "Did anything fail to publish this week, and why?" | What went out, what is queued and what failed, in plain words with the fix, and how the posts did |
| [`connect-channels`](skills/connect-channels/SKILL.md) | "Connect my LinkedIn" | A sign-in link you open yourself. Claude never asks for a password |

Nothing is posted until you say so. Claude shows you the text, the accounts and the time first.

## Install

In Claude Code:

```
/plugin install postwharf --marketplace rarora2026-gif/postwharf-skills
```

Then type `/mcp`, pick **postwharf** and sign in. You choose the PostWharf workspace on the sign-in page.

In the Claude app: Customize, Plugins, **Add**, Add marketplace, enter `rarora2026-gif/postwharf-skills`, then install **PostWharf**.

## What it needs

A [PostWharf](https://postwharf.com) account. PostWharf posts to every network you connect and keeps how each post did. Plans are at [postwharf.com/pricing](https://postwharf.com/pricing).

## Where your data goes

The skills send nothing anywhere but PostWharf's own server, `mcp.postwharf.com`, which you sign in to. PostWharf publishes each post to the networks you connected, and keeps your posts, their files and how each one did, as its [privacy policy](https://postwharf.com/privacy) describes. Deleting your PostWharf account deletes them.

## Help

[postwharf.com/contact](https://postwharf.com/contact) · [Terms](https://postwharf.com/terms) · [Privacy](https://postwharf.com/privacy)

## License

MIT.
