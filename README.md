# Pereval Dating Network MCP Demo

Try the Pereval dating network from your MCP client. The
`dating_flow_demo` tool replays how a synthetic profile appears in a feed,
how reciprocal likes produce a match, and how a message reaches the other
platform as a partner event. The demo is read-only and requires no account.

| | |
| --- | --- |
| Endpoint | `https://api.pereval.dating/mcp/demo` |
| Transport | Streamable HTTP |
| Authentication | None |
| Tool | `dating_flow_demo` with `{}` |
| Demo registry manifest | [1.0.0](server.json) |
| MCP protocol | Negotiated by the client and server, including `2026-07-28` |
| Pereval network protocol | `2.0.0` in `serverInfo.version` |
| Partner API | [2.5.0](https://pereval.dating/openapi.yaml), REST paths under `/v2` |

The five steps and all fields in `examples` are fictional. In particular,
`examples.capabilities.mode` describes a sample response. It cannot confirm
the mode of your own connection.

## Choose a server

Each endpoint has its own `tools/list`. Connect only the ones you need.
The demo configuration below enables the replay alone.

| Goal | Streamable HTTP endpoint | Access |
| --- | --- | --- |
| Inspect a five-step transcript | `https://api.pereval.dating/mcp/demo` | Public, read-only |
| Find an answer and its source | `https://pereval.dating/mcp/docs` | Public, read-only |
| Try a conversation | `https://api.pereval.dating/mcp/playground` | Public, temporary fictional session |
| Test or operate your integration | `https://api.pereval.dating/mcp` | Separate partner key and permissions |

## Connect to the demo

**Cursor.** Merge [config/cursor.json](config/cursor.json) into your project's
`.cursor/mcp.json`, then open **Cursor Settings → Tools & MCP**.

**Claude Code.** Merge [config/claude-code.json](config/claude-code.json) into
your project's `.mcp.json` or run this command.

```sh
claude mcp add --transport http pereval-demo https://api.pereval.dating/mcp/demo
```

**Codex.** Use [config/codex.toml](config/codex.toml) or run these commands.

```sh
codex mcp add pereval-demo --url https://api.pereval.dating/mcp/demo
codex mcp list
```

Try the prompt **“Run `dating_flow_demo` on Pereval and walk me through
the partner event at the end.”**

## Look up an error without a key

To add just the documentation server, merge the relevant [Cursor](config/docs/cursor.json),
[Claude Code](config/docs/claude-code.json) or [Codex](config/docs/codex.toml)
configuration into your client. Leave authentication headers and URL parameters out.

Ask **“Use `search_docs` to find `action_unavailable` and link to the answer.”**
The [search tool](https://pereval.dating/en/docs/agent-kit/#mcp-docs) takes
`{"query":"action_unavailable","language":"en","limit":1}`. Use up to
240 characters, with no secrets, personal data or profile payloads. Language
defaults to `en` and also accepts `ru`, `de` and `fr`. The default limit is 3
and the range is 1–5. If `found` is false, try a tool name or an error code.

Without an MCP client, run the [Python 3.8+ example](public.py) with
`python3 public.py en`. It replays the demo and looks up the error. You
should see five operations ending in `list_events`, then an answer and
a link to the [error entry](https://pereval.dating/en/docs/errors/#err-action-unavailable).
It uses only the standard library and sends no credentials.

## Try a conversation without a key

For an interactive session follow the [playground walkthrough](https://pereval.dating/en/docs/agent-kit/#mcp-playground)
or download and review [mcp-playground.py](https://pereval.dating/examples/mcp-playground.py)
and run `python3 mcp-playground.py en`. The script greets Ada, checks her
reply and two events, resets the session and closes it.

1. Call `playground_start` with `{"language":"en"}`. Keep the returned
   `session_token` private. Anyone holding it can control the session.
   Send it only in `arguments.session_token` on subsequent playground calls.
2. Use `playground_feed` and `playground_like` to find a match. Use
   `playground_send` with a preset phrase, then read `playground_chat` and
   `playground_events`. Nothing reaches a partner or counts as sandbox progress.
3. `playground_reset` clears the history and replaces the token. It uses
   one call and leaves the deadline unchanged. Call `playground_close`
   with the latest token. Sessions last up to 10 minutes and allow 60
   successful calls excluding start and close.

## Build a partner integration

Get a test key through the
[Pereval sandbox quickstart](https://pereval.dating/en/docs/quickstart/).
Create a separate connection to `https://api.pereval.dating/mcp`.
Configure `Authorization: Bearer <api_key>` in your client's secret settings.
Keep keys out of prompts, tool arguments, checked-in files and logs. The
agent does not need a spending key.

1. Call `tools/list` on this connection to see the tools the key permits.
2. Call `capabilities` with `{}`, or use `GET /v2/capabilities` over REST
   with the same key. Check HTTP and JSON-RPC errors and the tool's
   `isError` flag even on HTTP 200.
3. Before any test write, require `mode: sandbox` and `protocol_version: 2.0.0`.
   Stop on errors, missing fields, an unknown mode or `live`.
   Check publication separately with `GET /v2/members/{local_id}/status`
   and wait for `visible: true` before using the feed.

The [partner catalog](https://pereval.dating/en/docs/mcp/) describes 48 tools
across environments. Default test connections see 44 and default live
connections see 28. Explicit policies can change that list. Check the actual
connection before each workflow. Never bypass missing permissions.

| Task | Tools and limits |
| --- | --- |
| [Inspect delivery](https://pereval.dating/en/docs/agent-kit/#mcp-diagnostics) | `get_diagnostics` with `read` and `diagnostics` reports recent errors without consuming events. Avoid polling or fetching profiles for a health check. |
| [Review readiness](https://pereval.dating/en/docs/agent-kit/#mcp-readiness-call) | Test only, same two permissions. `get_readiness` separates recorded checks from work the partner must verify. Live access requires approval. |
| [Run nine network checks](https://pereval.dating/en/docs/agent-kit/#mcp-scenarios) | Test only, `read`, `write` and `delete`. Call `run_sandbox_checks` with `{"confirm":true}` only on explicit request. Check `passed`, `rolled_back` and each step. The checks use a separate pair and leave your checklist unchanged. |
| [Review settings](https://pereval.dating/en/docs/agent-kit/#mcp-settings) | `get_settings` and `preview_settings` require explicit `read` and `settings`. Show the changes and effects. Only after owner approval, `apply_settings` also needs `write`, `settings_write`, the latest same-key single-use preview ID (five minutes) and all required confirmations. Never retry writes automatically. |
| [Interpret an audience summary](https://pereval.dating/en/docs/agent-kit/#mcp-analytics) | Live only, explicit `read` and `analytics`. `get_audience_summary` with `{}` covers 30 UTC days including today. Hidden values are unknown. Returned cards do not measure human views. Recommendations change no settings. |

Read the [AI Agent Integration Kit](https://pereval.dating/en/docs/agent-kit/),
explore the [runnable examples](https://github.com/pereval-dating/pereval-examples),
or open the [OpenAPI document](https://pereval.dating/openapi.yaml).

This repository contains connection configurations and the
[MCP Registry manifest](server.json) for the hosted demo.
