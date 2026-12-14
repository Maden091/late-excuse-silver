#!/usr/bin/env python3
"""Print a single excuse for arriving late.

The joke is a negotiation the narrator was bound to lose:
an alarm makes its offer, snooze gets discussed like a
contract, and a pillow quietly wins the bargaining round.
It stays believable because nothing exotic happened, only
the oldest morning defeat there is, retold with a straight
face and a little wounded pride.
"""

# Two beats: the alarm opening the talks, then the pillow
# closing them. Keeping them apart makes the timing easy
# to adjust without rewriting the whole line.
OPENING = "My alarm rang, I negotiated snooze, "
CLOSING = "and somehow lost to a pillow."


def compose() -> str:
    """Assemble the excuse from its two beats."""
    return OPENING + CLOSING


def guard(text: str) -> str:
    """Refuse anything that is not exactly one clean line.

    Padding, an empty string, or an embedded line break all
    raise immediately, so a future tweak to either beat can
    never smuggle a second line into the printed excuse.
    """
    if not text or text.strip() != text:
        raise ValueError("excuse must be present and unpadded")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    return text


def main() -> None:
    print(guard(compose()))


if __name__ == "__main__":
    main()
