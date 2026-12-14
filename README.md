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
| Tool | `dating_flow_demo` |

## Connect

**Cursor.** Merge [config/cursor.json](config/cursor.json) into your project's
`.cursor/mcp.json`, then open **Cursor Settings → Tools & MCP**.

**Claude Code.** Merge [config/claude-code.json](config/claude-code.json) into
your project's `.mcp.json` or run:

```sh
claude mcp add --transport http pereval-demo https://api.pereval.dating/mcp/demo
```

**Codex.** Use [config/codex.toml](config/codex.toml) or run:

```sh
codex mcp add pereval-demo --url https://api.pereval.dating/mcp/demo
codex mcp list
```

In your client, ask: **“Run `dating_flow_demo` on Pereval and walk me through
the partner event at the end.”**

## Build a partner integration

Get a test key through the
[Pereval sandbox quickstart](https://pereval.dating/en/docs/quickstart/).
The partner endpoint is `https://api.pereval.dating/mcp`. Configure the key
as an authorization header through your client's secret settings, then call
`capabilities` and confirm that `mode` is `sandbox` before writing test data.

Read the [AI Agent Integration Kit](https://pereval.dating/en/docs/agent-kit/),
explore the [runnable examples](https://github.com/pereval-dating/pereval-examples),
or open the [OpenAPI document](https://pereval.dating/openapi.yaml).

This repository contains connection configurations and the
[MCP Registry manifest](server.json) for the hosted demo.

The partner API contract is [1.3.0](https://pereval.dating/openapi.yaml).
