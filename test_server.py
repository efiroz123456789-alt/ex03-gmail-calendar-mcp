"""Smoke test: start the server over stdio, list its tools, call list_events.

Run:  uv run test_server.py        (GOOGLE_PRIVATE_DIR must be set)
"""

import asyncio
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = Path(__file__).parent
EXPECTED = {"search_emails", "read_email", "create_draft",
            "list_events", "find_free_slots", "create_event"}


async def main() -> int:
    params = StdioServerParameters(
        command=sys.executable, args=[str(HERE / "server.py")], env=dict(os.environ))
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            names = {t.name for t in (await session.list_tools()).tools}
            print("tools/list ->", ", ".join(sorted(names)))
            assert names == EXPECTED, f"unexpected tools: {names ^ EXPECTED}"
            assert not any(w in n for n in names for w in ("send", "delete")), "forbidden tool"
            if not os.environ.get("GOOGLE_PRIVATE_DIR"):
                print("GOOGLE_PRIVATE_DIR not set - skipping the Google call.")
                return 0
            result = await session.call_tool("list_events", {"days_ahead": 1})
            print("tools/call list_events(days_ahead=1) ->")
            for block in result.content:
                print(getattr(block, "text", block))
            return 1 if result.isError else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
