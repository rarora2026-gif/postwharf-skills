---
name: delivery-receipts
description: Check what PostWharf published, what is queued and what failed, with each network's own result and reason, retry only the networks that failed when the person asks, and report how the posts did.
---

# Delivery receipts and failures

Read [connection and honesty rules](../../references/connection-and-honesty.md).

1. `health` names the networks that publish for real. A delivery to a network it
   does not name was recorded, not sent, and is never reported as published.
2. `list_queue` for recent and scheduled posts, and `list_events` for the receipts
   (published, failed, cancelled) in the order they happened.
3. For a post the person asks about, or any post that is failed or partial,
   `get_status` gives one delivery per channel: status, error and permalink.
   Report each network on its own line. Say plainly when nothing failed.
4. Explain a failure in the person's terms: a channel that needs reconnecting, a
   file the network refused, a caption over the limit. `explain_error` with the
   post or delivery id gives the plain explanation and what fixes it. Point to
   the fix.
5. Only when the person asks, `retry_post` sends the post again to the networks
   that failed, and only those. Then `get_status` again until they settle.

6. When the person asks how the posts did, `get_analytics` reports what each
   network counted: by network, with `compare` for the change on the period
   before, or by post. Report each network separately and never add networks
   together. A missing figure was not reported, which is not zero, and a post
   older than about 30 days is settled: its figures will not change.

Never recreate a post to retry it: that publishes it twice on the networks that
already have it.
