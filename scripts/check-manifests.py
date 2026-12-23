"""Check directory schemas and the client-to-server mapping before packaging."""

import json
from pathlib import Path
from urllib.request import urlopen

from jsonschema import FormatChecker
from jsonschema.validators import validator_for

ROOT = Path(__file__).resolve().parents[1]
CURSOR_SCHEMAS = (
    "https://raw.githubusercontent.com/cursor/plugins/"
    "b5e70a6cd5086d029e369b7c46c1852b396912a5/schemas/"
)
GATEWAY = "https://api.market/api/mcp/gateway"
CLAUDE = "https://api.market/api/mcp/claude"


def load(path):
    return json.loads((ROOT / path).read_text())


def validate(document, schema_url):
    with urlopen(schema_url, timeout=20) as response:
        schema = json.load(response)
    validator_for(schema)(schema, format_checker=FormatChecker()).validate(document)


def require_equal(value, expected, field):
    if value != expected:
        raise ValueError(f"{field}: expected {expected!r}, found {value!r}")


def main():
    registry = load("server.json")
    validate(registry, "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json")
    require_equal(registry["remotes"], [{"type": "streamable-http", "url": GATEWAY}], "registry transport")
    require_equal(load("gemini-extension.json")["mcpServers"]["api-market"]["httpUrl"], GATEWAY, "Gemini URL")
    for filename in ("plugin", "mcp"):
        validate(load(f"openai/{filename}.json"), f"https://agent-plugins.org/schemas/1.0.0/{filename}.schema.json")
    directory_links = registry["_meta"]["io.modelcontextprotocol.registry/publisher-provided"]
    for client, endpoint in (("claude", CLAUDE), ("cursor", GATEWAY)):
        marketplace = load(f".{client}-plugin/marketplace.json")
        entry, = marketplace["plugins"]
        package = Path(entry["source"])
        manifest = load(package / f".{client}-plugin/plugin.json")
        config = ".mcp.json" if client == "claude" else manifest["mcpServers"]
        server = load(package / config)["mcpServers"]["api-market"]
        require_equal(server["url"], endpoint, f"{client} MCP URL")
        require_equal(entry["name"], manifest["name"], f"{client} name")
        require_equal(marketplace["metadata"]["version"], manifest["version"], f"{client} package version")
        if client == "claude":
            require_equal(directory_links["documentationUrl"], manifest["homepage"], "registry documentation")
            for field, path in (("supportUrl", "contact"), ("privacyPolicyUrl", "privacy_policy"), ("termsOfServiceUrl", "terms_of_service")):
                require_equal(directory_links[field], f"https://api.market/{path}", f"registry {field}")
            require_equal(directory_links["clientIntegrationsUrl"], manifest["repository"], "registry integration repository")
        if client == "cursor":
            validate(marketplace, CURSOR_SCHEMAS + "marketplace.schema.json")
            validate(manifest, CURSOR_SCHEMAS + "plugin.schema.json")
    print("Registry, OpenAI and Cursor schemas, package versions and MCP transports passed.")


if __name__ == "__main__":
    main()
