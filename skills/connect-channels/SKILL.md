---
name: connect-channels
description: Connect a new social account to the PostWharf workspace, or explain why a network cannot be connected, without asking the person for any password.
---

# Connect a channel

Read [connection and honesty rules](../../references/connection-and-honesty.md).

1. `health`: its `delivers` list is the networks PostWharf publishes to, and
   `unsupported` is the networks it cannot connect or post to at all. For one of
   those, say so and stop; `connect_channel` does not offer it.
2. `list_channels` to see whether the network is already connected. A channel
   with `connected: false` needs reconnecting, not a second channel.
3. `connect_channel` with the network. Most networks return a sign-in link: give
   it to the person to open, and tell them to come back when they have approved
   access. Then call `connect_channel` again with the `state` it returned to
   finish. If it says the sign-in is still pending, wait for the person.
4. Some networks sign in two ways and the tool asks which (`connection_type`).
   Ask the person rather than guessing.
5. Never ask for a password, an app password, a bot token or a two-factor code in
   chat. Bluesky and Telegram connect with the account's own app password or bot
   token, so for those `connect_channel` only says to add the channel from
   Channels in the PostWharf dashboard; pass that on.
6. Finish with `list_channels` and confirm the new channel shows `connected: true`.

Removing a channel is done in the dashboard, not here.
