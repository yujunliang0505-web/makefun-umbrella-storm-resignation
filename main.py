"""The umbrella's shameless resignation, in one sentence."""

from pathlib import Path

LINE = (
    "I didn't break, I resigned: you sprinted through a sideways storm "
    "to a 9 a.m. meeting, and my contract clearly said 'light drizzle,' "
    "not wind-assisted waterboarding."
)
GATE = 200


def main():
    if not 1 <= len(LINE) <= GATE:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1..{GATE}")
    for spot in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({len(LINE)} chars): {LINE}")
        return
    raise SystemExit("no folder would accept the entry")


if __name__ == "__main__":
    main()
