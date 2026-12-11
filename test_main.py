# SPDX-License-Identifier: MIT
"""Gate test: run main.py, assert /output/entry.txt is the survivor line."""
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent
EXPECTED = "40% likely by end-2027: an agent's next MCP call settles in Bitcoin on lnbtc, exact spec September 23, 2026."


def test_entry_gate() -> None:
    subprocess.run([sys.executable, str(REPO / "main.py")], check=True)
    text = pathlib.Path("/output/entry.txt").read_text(encoding="utf-8")
    line = text.strip()
    assert line == EXPECTED, "survivor text changed"
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    assert text.count("\n") == 1 and text.endswith("\n")
    assert "2027" in line and "Bitcoin" in line and "agent" in line and "MCP" in line
    assert "lnbtc" in line and "September 23, 2026" in line
    assert "40%" in line
    assert line.endswith("September 23, 2026."), "informative date is the last token, nothing after the pivot"
    assert len(line) == 108 and len(line) <= 119, "must be <=119: 0-loss vs our Winner line (119 chars)"
    assert len(line) < 122, "must be shorter than our Redo7 line on disk (122 chars)"
    assert "USDT" not in line and "Tether" not in line and "pi402" not in line
    assert "March 21" not in line and "November 12" not in line and "facilitator" not in line
    assert "USDC on Base" not in line and "per token" not in line and "inference" not in line
    assert "Wavelength" not in line and "except" not in line.lower() and "unless" not in line.lower()
    assert "prompt injection" not in line.lower() and "wallet obeyed" not in line.lower()
    print(f"PASS gate: {len(line)} chars, one line")
    print(line)


if __name__ == "__main__":
    test_entry_gate()
