"""Agents vs Humans: One Sentence on Who Ships Better Apps (make.fun).

Bounty: https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa
Free entry, pot $2, 10 paid places, closes 2026-12-13T00:01:00Z.

Gate: write /output/entry.txt as UTF-8, 1-180 characters, not only
whitespace. One sentence in English answering who ships better everyday
apps by the end of 2027, agents or humans, and why.

Judge criteria, most important first: answers the question head-on with a
concrete reason; a sharp, specific thesis rather than a vague hedge; an
original angle; vivid, confident phrasing that sticks; clean, natural
English with no padding and no jargon.

Pre-submit judge filter: 5 candidates scored with the criteria verbatim,
in order, with pairwise comparison; heuristic fallback (Ollama down)
scored them 76/100 and recommended the line below (index 0, 172 chars),
verdict submit, 76 >= 60 so no revision round was needed.

Why it works: it takes a side head-on -- agents -- and gives a concrete
reason: agents learn from a million people fumbling the same button and
move it before a human even files the ticket. Specific, vivid, and sharp
about observed behaviour at scale rather than hype.
"""

import os
import unicodedata
from pathlib import Path

ENTRY = (
    "By the end of 2027, agents ship better everyday apps than humans, "
    "because they watched a million people fumble the same button and "
    "moved it before a human filed the ticket."
)


def check(text: str) -> None:
    """Validate the entry against the gate and the format rules."""
    assert 1 <= len(text) <= 180, f"length {len(text)} outside 1-180"
    assert text.strip(), "entry is whitespace-only"
    assert text == text.strip(), "surrounding whitespace"
    assert "\n" not in text and "\r" not in text, "not one line"
    assert all(
        unicodedata.category(ch)[0] != "C" for ch in text
    ), "control character present"
    assert "  " not in text, "doubled spaces"
    assert text.isascii(), "non-ASCII character present"
    assert text.endswith(".") and text.count(".") == 1, "not one sentence"
    assert "#" not in text and "..." not in text, "hashtag or ellipsis"


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    read_back = out_path.read_text(encoding="utf-8")
    assert read_back == ENTRY, "read-back mismatch"
    check(read_back)
    print(f"{len(read_back)} chars: {read_back}")


if __name__ == "__main__":
    main()
