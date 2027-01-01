"""Request headers for the hosted DataXAPI MCP endpoint."""

from __future__ import annotations

import re
from urllib.parse import parse_qs, urlsplit

_CHANNEL = re.compile(r"^[a-z0-9][a-z0-9._-]{0,39}$")


def source_header(url: str, fallback: str = "dataxapi-mcp-pypi") -> str:
    try:
        parts = urlsplit(url)
        port = parts.port
    except ValueError:
        return fallback
    if parts.scheme != "https" or parts.hostname != "api.dataxapi.com" or port not in (None, 443):
        return fallback
    if parts.path != "/mcp":
        return fallback
    channels = parse_qs(parts.query, keep_blank_values=True).get("ch", [])
    if len(channels) != 1 or not _CHANNEL.match(channels[0]):
        return fallback
    return f"mcp.{channels[0]}"


def remote_headers(url: str, key: str, version: str) -> dict[str, str]:
    headers = {"User-Agent": f"dataxapi-mcp/{version} python", "X-Source": source_header(url)}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    return headers
