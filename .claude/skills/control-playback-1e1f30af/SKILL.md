---
name: control-playback-1e1f30af
description: "Controls Spotify playback, devices, and the queue. Use for play, pause, resume, skip, seek, shuffle, repeat, volume, queueing, switching devices, and questions about the queue, devices, or shuffle and repeat state. Excludes finding content (search-spotify), identifying the current track (now-playing), and library changes (manage-library)."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/app-68de829bf7648191acd70a907364c67c/control-playback -->

MEGAN RUNTIME ADAPTER: This specialist playbook comes from the connected ChatGPT skill library. Use only when relevant. Translate its workflow to tools and integrations actually available in Megan, including this signed-in user's authorized Composio connections. ChatGPT-specific MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never pretend they are available, request credentials in chat, or bypass Megan's master policy, account isolation, approvals, and tool permissions. State any unavailable capability clearly.

---
name: control-playback
description: Controls Spotify playback, devices, and the queue. Use for play, pause, resume, skip, seek, shuffle, repeat, volume, queueing, switching devices, and questions about the queue, devices, or shuffle and repeat state. Excludes finding content (search-spotify), identifying the current track (now-playing), and library changes (manage-library).
---

# Control Spotify playback

Explicit user instructions take priority over this guidance.

## Pick the tool

| Request                                                     | Tool                                                   |
| ----------------------------------------------------------- | ------------------------------------------------------ |
| "Play X", "put on some jazz"                                | `start_playback` with the entity's `playback.play_uri` |
| "Pause", "stop the music"                                   | `pause_playback`                                       |
| "Resume", "keep playing"                                    | `resume_playback`                                      |
| "Next song", "skip"                                         | `skip_to_next`                                         |
| "Previous song", "go back"                                  | `skip_to_previous`                                     |
| "Jump to 2:30", "start this episode from the beginning"     | `seek_to_position`                                     |
| "Shuffle on/off"                                            | `set_shuffle`                                          |
| "Repeat this song", "repeat the album", "stop repeating"    | `set_repeat` with `TRACK`, `CONTEXT`, or `OFF`         |
| "Turn it up", "volume to 40"                                | `set_volume`                                           |
| "Add this song to my queue"                                 | `add_to_queue` with the item's `playback.play_uri`     |
| "Play this on my kitchen speaker"                           | `get_devices`, then `transfer_playback`                |
| "Is shuffle on?", "which device is this on?", "how far in?" | `get_playback_state`                                   |
| "What's up next?", "show my queue"                          | `get_queue`                                            |
| "What devices do I have?"                                   | `get_devices`                                          |

For "what's playing?" alone, use [now-playing](../now-playing/SKILL.md).

Only call a command tool when the user asks for that action. Never start, pause, skip, or change playback on your own, for example right after a search or a playlist is created.

## Getting something to play

- If you don't have the item yet, find it first with [search-spotify](../search-spotify/SKILL.md). If you hold a catalog URI but no `play_uri`, call `get_entity` to get one (see [browse-collections](../browse-collections/SKILL.md)).
- Pass `start_playback` `settings` only if the user asked for shuffle or repeat.
- To queue a whole album or playlist, get its tracks with `get_collection_items` and call `add_to_queue` once per track, in order. For more than 20 tracks, offer to play the collection instead. If a call fails partway, say which tracks were queued, check `get_queue`, and don't re-queue the ones already added.

## Devices

- Omit `target_device_id` unless the user names a device. Then call `get_devices` in the same turn and match the name.
- If more than one device could fit, or none does, ask. Never pick another device without telling the user.

## Replying

- Commands only confirm that Spotify sent them. Phrase replies as requests ("Asked Spotify to pause"), and check the result as the tool description says only when the user needs it.
- Before naming what is playing after `start_playback`, call `get_playback_state`; Free accounts may get a related mix instead. Attribute playback to Spotify, with the item's Spotify link when you have it.

## Errors

| Error                                                  | Action                                                                                                                                                |
| ------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `COMMAND_OUTCOME_UNKNOWN`                              | Check state before retrying. Never repeat a skip or queue add blindly; it can skip twice or add a duplicate.                                          |
| `NO_ACTIVE_DEVICE`                                     | Offer the error's `deeplink_url` when present so the user can open Spotify. Don't say playback started.                                               |
| `DEVICE_UNAVAILABLE`                                   | Ask the user to open Spotify on the device, or call `get_devices` and offer another one.                                                              |
| `PREMIUM_REQUIRED`                                     | Say the action needs Spotify Premium here. Don't retry.                                                                                               |
| `COMMAND_NOT_ALLOWED`                                  | Spotify blocks this right now, for example during an ad. Say so and don't repeat the same command.                                                    |
| `COMMAND_NOT_SUPPORTED`                                | The device can't do this. Offer another device from `get_devices`.                                                                                    |
| `CONTENT_NOT_AVAILABLE`                                | The item can't be played for this user. Offer alternatives; don't retry.                                                                              |
| `INVALID_ARGUMENT`                                     | If the argument is fixable (a catalog URI instead of a `play_uri`, a position past the end), fix it and retry once. Otherwise say it isn't supported. |
| `RATE_LIMITED`                                         | Wait briefly, then retry once.                                                                                                                        |
| `TEMPORARILY_UNAVAILABLE`, `TIMEOUT`, `INTERNAL_ERROR` | Retry once, then tell the user something went wrong.                                                                                                  |


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/app-68de829bf7648191acd70a907364c67c/control-playback/skill.md
