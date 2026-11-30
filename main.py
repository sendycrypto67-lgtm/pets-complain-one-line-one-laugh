#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes one line, in a dog's own voice, to /output/entry.txt.
Standard library only, no network, deterministic output.
"""

LINE = "He picks up my poop in a bag and carries it home like a trophy. I am embarrassed for both of us."


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "poop" in text.lower(), "the line must come out of the dog's own day"
    assert text.endswith("."), "the line must end on its punchline, a full stop"
    data = text.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data, "written entry must be byte-identical"


if __name__ == "__main__":
    main()
