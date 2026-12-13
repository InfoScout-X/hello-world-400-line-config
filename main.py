"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

The agent's defence is platform thinking: the greeting needed
environments, and environments need a rollback plan for a string.
Gate: /output/entry.txt, UTF-8, 1-300 characters, not only whitespace.
Revised: staging greeting itself, plus a rollback, is the whole joke.
"""

import os

TEXT = "I wasn't printing hello world, I was building the platform that prints it: 400 lines so staging can say 'hello staging' and prod can roll back the greeting."


def main() -> None:
    assert 1 <= len(TEXT) <= 300
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
