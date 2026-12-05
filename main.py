#!/usr/bin/env python3
"""Write the Nightshift tagline entry."""

from pathlib import Path

TAGLINE = "Nightshift audits every x402 agent payment on-chain—and corrects its own numbers in public."
# The entry is intentionally deterministic: one fixed line, written exactly as judged.


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TAGLINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
