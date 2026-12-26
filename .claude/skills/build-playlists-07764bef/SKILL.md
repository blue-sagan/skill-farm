---
name: build-playlists-07764bef
description: "Use when the user asks to create or edit a Spotify playlist, including building one from songs in the chat, adding or removing tracks, renaming, redescribing, making it collaborative, or saving a playback speed on its tracks. Excludes recommendations only, finding existing playlists, saving someone else's playlist, audiobooks in playlists, and changing current playback."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/app-68de829bf7648191acd70a907364c67c/build-playlists -->

MEGAN RUNTIME ADAPTER: This specialist playbook comes from the connected ChatGPT skill library. Use only when relevant. Translate its workflow to tools and integrations actually available in Megan, including this signed-in user's authorized Composio connections. ChatGPT-specific MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never pretend they are available, request credentials in chat, or bypass Megan's master policy, account isolation, approvals, and tool permissions. State any unavailable capability clearly.

---
name: build-playlists
description: Use when the user asks to create or edit a Spotify playlist, including building one from songs in the chat, adding or removing tracks, renaming, redescribing, making it collaborative, or saving a playback speed on its tracks. Excludes recommendations only, finding existing playlists, saving someone else's playlist, audiobooks in playlists, and changing current playback.
---

# Build and edit playlists

Explicit user instructions take priority over this guidance.

## Confirm intent first

- Only create a playlist when the user clearly asks for one. "Suggest workout songs" or "find me a party playlist" is a search, not a creation (see [search-spotify](../search-spotify/SKILL.md)).
- Hypothetical or tentative asks ("I might want a playlist...") wait until the user confirms.
- If the request has no detail ("make me a playlist"), ask for a mood, genre, activity, or artists before calling anything.
- `generate_playlist` builds music playlists only. For a playlist of specific podcast episodes, use `create_playlist` + `add_playlist_items` with the episode URIs.
- Audiobooks can't be added to playlists (only tracks and episodes can). Offer to save the audiobook instead.

## Pick the path

| Situation                                                                                             | Path                                                                                   |
| ----------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| User describes a vibe, theme, activity, or artists and wants Spotify to choose tracks                 | `generate_playlist`                                                                    |
| User wants specific tracks: a list they gave, songs from earlier in the chat, a tracklist from a file | `create_playlist`, then `add_playlist_items`                                           |
| `generate_playlist` didn't produce a playlist (see below)                                             | `search` for tracks, then `create_playlist` + `add_playlist_items`, if the user agrees |

## generate_playlist

- `prompt` must start with the creation intent ("Create a...", "Make a..."). Add it if the user's wording lacks it.
- Keep the user's original language and context words ("my", "by", "from"). Replace private user identifiers with "me"/"my"; preserve artist, author, narrator, and content names exactly. Merge multi-turn context into one request. Convert durations to minutes. Do not add constraints the user didn't ask for.
- `language`: the user's BCP 47 locale. Required.
- The playlist is private to the user.
- Requires a signed-in user with Spotify Premium. If the response carries `NOT_SUBSCRIBED` or the explanation `PREMIUM_REQUIRED_FALLBACK`, no playlist was created. Tell the user that generating playlists from a description needs Spotify Premium, and offer to build one from search results with `create_playlist` and `add_playlist_items` instead.
- Tracks are assembled after the call returns. The playlist link is valid right away; share it. To read the tracks, call `get_collection_items` on the playlist URI and follow its polling rules (see [browse-collections](../browse-collections/SKILL.md)).

## create_playlist + add_playlist_items

1. Resolve each track to a URI first with `search` or `query_catalog`. Never invent or guess URIs.
2. `create_playlist` with `name` (required) and optional `description`. New playlists are private.
3. Check that the tool call succeeded (no JSON-RPC error and neither `isError` nor `is_error` is true), then take `entity.uri`.
4. `add_playlist_items` with `playlist_uri` and `uris` (tracks and episodes only, up to 100 per call; split larger lists). Items append to the end.
5. Check every `add_playlist_items` response. On failure, stop and tell the user which batches were added and which failed; don't describe a partially populated playlist as complete.
6. Share the playlist link from the `create_playlist` response. The new playlist is not in the user's library (`library_status: NOT_SAVED`); only call `save_to_library` if the user asks to keep or save it.

## Editing an existing playlist

- If `can_edit_items` is false, don't try to edit; tell the user they can't edit this playlist. If it is absent (common for collaborative playlists), editability is unknown: go ahead when the user asks, and rely on the tool's `NOT_PERMITTED` error.
- `add_playlist_items`: append tracks or episodes.
- `remove_playlist_items`: removes every occurrence of each URI. Confirm with the user before removing items they did not name explicitly.
- `update_playlist_details`: change `name`, `description`, or `collaborative`. Send at least one.
- `set_playlist_items_speed`: save a speed on tracks in this playlist, not on the currently playing song. Use only when the user asks to change playlist track speeds.

## Playlist track speed

- For an existing playlist, reuse its URI from the conversation. If the user identifies it by name, find it with [search-spotify](../search-spotify/SKILL.md) before editing. If the user asks to create a playlist and save track speeds, create it using the path above, then wait for `add_playlist_items` to succeed or poll a generated playlist with `get_collection_items` until its tracks are ready (see [browse-collections](../browse-collections/SKILL.md)).
- If the playlist and track URIs are already known and the user specifies speeds, use them without searching or listing the playlist again. For a target tempo, page through `get_collection_items` for track URIs and BPM; try `get_entity` for missing BPM, then calculate speeds as the tool describes. Report tracks skipped because BPM remains unavailable or their required speed is out of range, rather than promising the entire playlist will match.
- For large edits, group distinct track URIs into calls within the tool's limits, counting every copy of a track toward the row limit. Check each call before sending the next; if it exceeds the row limit, send fewer tracks in that call. If one track alone exceeds the limit, say it cannot be changed by this tool.
- If a speed result is `UNKNOWN`, read the playlist with `get_collection_items` before retrying. If a later call fails, report which tracks were already saved instead of claiming the whole playlist was updated.

## Handoffs

- Tracks from an earlier search, query_catalog, or browse-collections result are already resolved: reuse their URIs instead of searching again.
- "Add what's playing to my playlist": get the URI with `get_currently_playing` (now-playing), then `add_playlist_items`.

## Reading the result

On success, edit tools return MCP `isError: false`; `create_playlist` also returns the created playlist in `entity`. On failure, they return `isError: true`, `is_error: true` and the reason in `error.error_code`:

| Outcome                                     | Meaning                                                               | Action                                                                                                                                                                                                                                                                                   |
| ------------------------------------------- | --------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Successful tool response                    | Done                                                                  | Confirm to the user with the playlist link                                                                                                                                                                                                                                               |
| `NOT_FOUND`                                 | Playlist doesn't exist                                                | Re-check the URI; don't retry blindly                                                                                                                                                                                                                                                    |
| `NOT_PERMITTED`                             | User can't edit it                                                    | Tell the user; offer to create their own copy                                                                                                                                                                                                                                            |
| `CHANGE_FAILED`, `BACKEND_ERROR`, `TIMEOUT` | Unexpected failure; the change may still have applied                 | Don't retry `create_playlist` or `add_playlist_items`, which would duplicate the playlist or its tracks. Tell the user it may not have worked and offer to check the playlist with `get_collection_items`. `remove_playlist_items` and `update_playlist_details` are safe to retry once. |
| `INVALID_ARGUMENT`                          | A bad argument or a playlist limit; `error.message` names the problem | Fix the argument; don't retry the same call                                                                                                                                                                                                                                              |
| `RATE_LIMITED`                              | Too many requests; nothing changed                                    | Wait a moment, then retry once                                                                                                                                                                                                                                                           |
| `REQUEST_REJECTED`                          | The playlist service rejected the edit; nothing changed               | Tell the user; don't retry the same call                                                                                                                                                                                                                                                 |

Only confirm a change after receiving a successful tool response. A JSON-RPC error, `isError: true`, `is_error: true`, or a missing response is not confirmation. Exception: `set_playlist_items_speed` can report `isError: true` for partial success; confirm only tracks with `APPLIED` in `results`.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/app-68de829bf7648191acd70a907364c67c/build-playlists/skill.md
