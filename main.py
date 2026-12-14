"""Write one bathroom-mirror note to /output/entry.txt.

The note is a single fixed line: a dry little household announcement
with a warm ending, the kind of thing left on a mirror for someone
you share a sink (and a spider) with.
"""

from pathlib import Path

NOTE = (
    "The spider by the sink pays no rent, but he waved, so he's "
    "family now. So are you, unfortunately. Breakfast is on me."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
