---
name: publish-posts
description: Write and publish or schedule a single post with PostWharf, with or without images and video, to one or several connected channels, and report what each network did with it.
---

# Publish or schedule a post

Read [connection and honesty rules](../../references/connection-and-honesty.md).

1. `get_workspace` for the brand and its time zone, then `list_channels`. Use only
   channels with `connected: true`. If the person named networks, match them to
   channels; if a named network has no connected channel, say so.
2. `describe_networks` for the networks involved: the text ceiling, how many
   pictures and videos each takes, and the shapes (`post_types`) each lists.
   Fit the text to the tightest ceiling, or write a shorter version for that
   channel in `overrides`.
3. Media. A file the person already hosts goes through `upload_media` with its
   URL. A file you made or were given goes through `stage_upload` (exact type and
   exact byte count), then the PUT it returns. Write alt text for every picture
   with `describe_media` when you register it. Pick a video's cover with
   `set_video_cover` if the person cares which frame shows. For a Reel on
   Instagram, `search_music` finds a song or a trending sound; its
   `audio_configuration` goes in that channel's `overrides` options.
4. Shape per channel. Several pictures are a `carousel` where the network lists
   one; a vertical video is a `reel` or `short`. Set `post_type` per channel in
   `overrides` when the channels are on different networks.
5. `validate_post` takes exactly what you are about to send and says, for every
   channel, whether it would be accepted and why not. Fix what it names first.
   Confirm the text, channels and time with the person unless they already gave
   all three. Then `create_post` to publish now, or `schedule_post` with
   `publish_at`. A bare wall-clock time such as `2026-12-01T09:00` is read in the
   workspace's zone; add an offset only for an exact instant.
6. `get_status` until every delivery settles. Report each network separately with
   its link. If one failed, `retry_post` sends it again to that network alone.
   Never create the same post twice.

Saving instead of sending: `save_draft`, and later `publish_draft` or
`update_post`. To pull a scheduled post or throw a draft away: `cancel_post`.
