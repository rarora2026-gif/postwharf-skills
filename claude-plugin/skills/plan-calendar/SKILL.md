---
name: plan-calendar
description: Plan and queue a batch of posts with PostWharf, such as a month of posts three times a week, in the workspace's own time zone, and report each one separately.
---

# Plan a content calendar

Read [connection and honesty rules](../../references/connection-and-honesty.md).

1. `get_workspace` for the time zone and `list_channels` for connected channel ids.
   `list_queue` shows what is already scheduled, so the plan does not double up.
2. Agree the cadence and the dates with the person: how many posts, which days,
   what time, which channels. Write the posts and show the plan as a list of
   date, time, channels and text before queueing anything.
3. Check any post you are unsure of with `validate_post`, which answers for every
   channel without creating anything. Then queue the approved plan with
   `schedule_many`: one call for the whole batch,
   each post with its own `publish_at` as a bare wall-clock time so 09:00 stays
   09:00 through a daylight-saving change. Set an `idempotency_prefix` so the
   batch can be sent again safely if the call is interrupted.
4. Report each post from the response separately: scheduled, or refused with the
   reason. Fix and resend only the refused ones.
5. Changes later: `update_post` edits a queued post, `cancel_post` removes one.
   Never cancel or edit a post the person did not name.

Posts that should wait for approval go in as drafts with `save_draft` instead,
and `list_drafts` shows them.
