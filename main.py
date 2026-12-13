"""config-file-excuse: one-line entry for a make.fun bounty.

Writes the agent's excuse for a 400-line config file that prints
hello world to /output/entry.txt and prints it.
"""

from pathlib import Path

# The excuse, in the agent's own voice: job security through config.
LINE = (
    "One line for hello world and you don't need an agent; "
    "400 lines of config and you'll need me forever just to explain it."
)

# Gate: UTF-8, 1-300 characters, a single line, not only whitespace.
assert "\n" not in LINE and 1 <= len(LINE) <= 300 and LINE.strip()


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
