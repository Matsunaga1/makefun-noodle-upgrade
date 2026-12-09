"""Entry for make.fun's "One Instant Noodle Pack, One Genius Upgrade".

Writes one sentence describing the single best upgrade for a packet
of instant noodles to /output/entry.txt.
"""

import os

LINE = "Melt one slice of American cheese into the broth as it boils: it melts into a silky, golden sauce that clings to every springy strand like rich tonkotsu."


def main() -> None:
    assert len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
