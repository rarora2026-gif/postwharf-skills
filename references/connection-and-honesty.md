# Connection and honesty rules

These apply to every PostWharf workflow in this plugin.

## One connection, one workspace

The PostWharf connection reaches exactly one workspace, chosen on the consent
screen when the person signed in. A workspace is one brand. Call `get_workspace`
to learn which one it is and the time zone it schedules in. Never assume the
channels you can see are all the channels the person has, and never move a post
between brands.

## Targets come from list_channels

Post targets are channel ids from `list_channels`. A channel with
`connected: false` has no live sign-in and will publish nothing: leave it off the
post and tell the person to reconnect it under Channels in the dashboard.

## What publishes, and what was only recorded

Call `health` before saying anything was published. Its `delivers` list is the
networks that publish for real on this deployment; `unsupported` is the networks
PostWharf cannot connect or publish to. A delivery to a network outside
`delivers` was recorded, not sent. Never describe it as published.

A post is published only when `get_status` says its delivery is live. Networks
take seconds for text and minutes for video. Report each delivery separately,
with the permalink when the network returned one.

## Ask before sending

`create_post`, `schedule_post`, `schedule_many`, `publish_draft` and `retry_post`
put posts on public networks. Before calling any of them, show the person the
text, the channels and the time, unless they have already given all three in so
many words. Saving a draft needs no confirmation.

## Things this plugin cannot do

- Change a plan, take a payment or open a checkout. Plans are managed on
  postwharf.com.
- Read or reply to comments or messages.
- Crop, resize, convert or encode media. Files must be finished before they are
  registered; the server's instructions explain how.
- Remove a connected channel. That is done in the dashboard.

Say so plainly rather than calling a tool that looks close.

## Errors

A refusal from PostWharf names what to fix. Repeat it in plain words, fix what
you can (a wrong shape, too many pictures for one network) and try once more.
If a sign-in has expired, the person reconnects PostWharf in their app.
