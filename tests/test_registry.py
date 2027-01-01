"""Offline checks for the three hosted public servers and client setup."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
GUIDE = "https://pereval.dating/en/docs/agent-kit/#"
SERVERS = {
    # Client name, registry suffix, endpoint and section in the setup guide.
    "demo": ("mcp", "https://api.pereval.dating/mcp/demo", "try-the-demo-without-an-account"),
    "docs": ("docs", "https://pereval.dating/mcp/docs", "mcp-docs"),
    "playground": ("playground", "https://api.pereval.dating/mcp/playground", "mcp-playground"),
}


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


class RegistryTest(unittest.TestCase):
    def test_servers(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        commands = []
        for client, (suffix, url, anchor) in SERVERS.items():
            name = "pereval-" + client
            manifest = "server.json" if client == "demo" else f"servers/{client}/server.json"
            config = ROOT / "config"
            if client != "demo":
                config /= client
            with self.subTest(client=client):
                data = read_json(ROOT / manifest)
                self.assertEqual(data["name"], "io.github.pereval-dating/pereval-" + suffix)
                self.assertRegex(data["version"], r"^\d+\.\d+\.\d+$")
                self.assertTrue(0 < len(data["description"]) <= 100)
                self.assertEqual(data["websiteUrl"], GUIDE + anchor)
                self.assertEqual(data["remotes"], [{"type": "streamable-http", "url": url}])
                self.assertNotIn("packages", data)
                self.assertIn(f"[pereval-{suffix}]({manifest})", readme)
                self.assertEqual(read_json(config / "cursor.json"),
                                 {"mcpServers": {name: {"url": url}}})
                self.assertEqual(read_json(config / "claude-code.json"),
                                 {"mcpServers": {name: {"type": "http", "url": url}}})
                self.assertEqual((config / "codex.toml").read_text().strip(),
                                 f'[mcp_servers.{name}]\nurl = "{url}"')
                commands.extend([f"claude mcp add --transport http {name} {url}",
                                 f"codex mcp add {name} --url {url}"])
        self.assertCountEqual(re.findall(r"^(?:claude|codex) mcp add .*", readme, re.M), commands)


if __name__ == "__main__":
    unittest.main()
