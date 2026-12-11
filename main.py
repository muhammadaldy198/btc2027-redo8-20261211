# SPDX-License-Identifier: MIT
"""Write the one-line 2027 Bitcoin and AI-agent forecast to /output/entry.txt.

Survivor: one next MCP call settling in Bitcoin on lnbtc (the x402 exact
Lightning scheme), merged September 23, 2026. Revised after the spoken pass:
"next MCP call" keeps one checkable unit and reads in a single breath.
"""
import pathlib

LINE = "40% likely by end-2027: an agent's next MCP call settles in Bitcoin on lnbtc, exact spec September 23, 2026."
assert 1 <= len(LINE) <= 200 and "\n" not in LINE
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")
