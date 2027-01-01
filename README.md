# Pereval Dating Network MCP servers

Connect to any of three public servers over Streamable HTTP. They work
without an account or API key. Keep credentials and personal data out
of requests. Each server has its own `tools/list`.

## Choose a server

| Goal | Connection guide | Registry manifest |
| --- | --- | --- |
| Replay a five-step example | [Demo](#connect-to-the-demo) · `https://api.pereval.dating/mcp/demo` | [pereval-mcp](server.json) |
| Find an API answer with a source link | [Documentation](#look-up-an-error-without-a-key) · `https://pereval.dating/mcp/docs` | [pereval-docs](servers/docs/server.json) |
| Filter profiles, match and chat with fictional people | [Playground](#try-a-conversation-without-a-key) · `https://api.pereval.dating/mcp/playground` | [pereval-playground](servers/playground/server.json) |

To test your own integration or work with real participants, use the
[separate partner connection](#build-a-partner-integration) with a key.
The public servers never access your platform or advance its test checklist.

## Connect to the demo

The read-only `dating_flow_demo` tool accepts `{}`. It shows how a fictional
profile appears in a feed, how reciprocal likes produce a match and how
a message reaches the other platform as an event. All fields in `examples`
are fictional. In particular, `examples.capabilities.mode` describes a sample
response. Check your own connection separately.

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

Choose the command for your client.

```sh
claude mcp add --transport http pereval-docs https://pereval.dating/mcp/docs
```

```sh
codex mcp add pereval-docs --url https://pereval.dating/mcp/docs
```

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

Merge the [Cursor](config/playground/cursor.json), [Claude Code](config/playground/claude-code.json)
or [Codex](config/playground/codex.toml) configuration, or run the command for your client.

```sh
claude mcp add --transport http pereval-playground https://api.pereval.dating/mcp/playground
```

```sh
codex mcp add pereval-playground --url https://api.pereval.dating/mcp/playground
```

Try **“Start a fictional session in English, find Ada in Berlin, like her profile
and say hello if she likes me back. Show me the conversation and close the
session. Keep the token private.”**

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

These instructions require a server with dedicated MCP credentials. In the
dashboard, select your test platform and issue a TEST MCP key. Use a separate
connection to `https://api.pereval.dating/mcp`. Configure the client’s secret
manager to send `Authorization: Bearer <mcp_key>` from `PEREVAL_MCP_KEY`.
Use a different MCP key for LIVE. Keep API keys, spending credentials and
webhook secrets in the application. Keep all keys out of prompts, tool
arguments, source control and logs.

1. Call `tools/list` on the partner server. Access depends on the environment,
   the connection policy and the permissions of this key.
2. Call `capabilities` with `{}`. Check HTTP and JSON-RPC errors and the tool’s
   `isError` flag even on HTTP 200.
3. Before any test write, require `mode: sandbox` and `protocol_version: 2.0.0`.
   Stop on errors, missing fields, an unknown mode or `live`. The application
   checks `visible: true` on `GET /v2/members/{local_id}/status` with its
   own REST key before discovery and verifies `404 not_found` after removal.

The [partner catalog](https://pereval.dating/en/docs/mcp/) describes 48 tools
across environments. TEST has 44 by default and up to 47. LIVE starts with
`capabilities` and `list_languages` and allows at most seven tools including the
optional diagnostics, settings and audience tools below. Profiles, discovery,
likes, chats, events and commerce are TEST-only over MCP, including reads.
Use the application's REST client for actual member operations.

When migrating, remove the API credential from the agent. If it previously had
REST access, rotate the application’s API key and revoke its old version after
the switch. Revoking the MCP credential alone cannot revoke REST access.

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

## Registry releases

Each Git tag publishes one manifest. Use `vX.Y.Z` for the demo,
`docs-vX.Y.Z` for documentation search and `playground-vX.Y.Z` for the
playground. Each manifest has its own release version. The MCP handshake
reports the running server's version in `serverInfo.version`. The client and
server negotiate the MCP protocol version separately.

Run `python3 tests/test_registry.py`
with Python 3.8 or later to check the manifests and client configurations.
