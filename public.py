"""Read the public Pereval demo and search its documentation. Python 3.8+."""
import http.client
import json
import sys
from urllib.parse import urlsplit

DEMO = "https://api.pereval.dating/mcp/demo"
DOCS = "https://pereval.dating/mcp/docs"
MAX_BYTES = 1024 * 1024


def call(endpoint, name, arguments):
    url = urlsplit(endpoint)
    request = {
        "jsonrpc": "2.0", "id": 1, "method": "tools/call",
        "params": {"name": name, "arguments": arguments},
    }
    # Both endpoints accept a single stateless request with no credentials.
    conn = http.client.HTTPSConnection(url.hostname, timeout=15)
    try:
        conn.request("POST", url.path, json.dumps(request).encode(), {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "MCP-Protocol-Version": "2025-11-25",
        })
        response = conn.getresponse()
        if response.status != 200:
            sys.exit(f"{name} returned HTTP {response.status}")
        raw = response.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            sys.exit(f"{name} returned too much data")
        reply = json.loads(raw)
    finally:
        conn.close()
    if "error" in reply or reply["jsonrpc"] != "2.0" or reply["id"] != 1:
        sys.exit(f"{name} returned a JSON-RPC error or an unexpected response")
    if reply["result"].get("isError", False) is not False:
        sys.exit(f"{name} reported a tool error")
    return reply["result"]["structuredContent"]


def main(language):
    demo = call(DEMO, "dating_flow_demo", {})
    if demo["mode"] != "demo":
        sys.exit("Unexpected demo mode")
    for step in demo["steps"]:
        print(step["operation"], step["description"])

    search = call(DOCS, "search_docs", {
        "query": "action_unavailable", "language": language, "limit": 1,
    })
    if search["language"] != language:
        sys.exit("Unexpected response language")
    if search["found"] is False:
        sys.exit(search["message"])
    first = search["results"][0]
    print(first["title"], first["answer"], first["url"], sep="\n")


if __name__ == "__main__":
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] not in ("en", "ru", "de", "fr")):
        sys.exit("Usage: python3 public.py [en|ru|de|fr]")
    try:
        main(sys.argv[1] if len(sys.argv) == 2 else "en")
    except (OSError, http.client.HTTPException, KeyError, TypeError, ValueError,
            AttributeError, IndexError):
        sys.exit("Public example failed. Check the connection and response format.")
