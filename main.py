"""One line, real laughs: life with AI assistants.

The joke: a love letter is the one document where forever needs no
evidence, and an assistant is the one reader who would ask for some.
One sentence, punch on the final word, no framing around it.
"""

import os

ENTRY = 'My assistant proofread my love letter and asked for sources on "forever."'


def output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isabs(raw):
        return raw
    base = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, raw)


def self_check(text):
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be whitespace only"
    assert chr(10) not in text and chr(13) not in text, "entry must be one line"
    for char in text:
        code = ord(char)
        assert code >= 32 and code != 127, "entry must hold no control characters"
    assert "  " not in text, "single spaces only"
    assert text.endswith('."'), "entry ends on the quoted punch word"
    body = text[:-2]
    assert "." not in body and "!" not in body and "?" not in body, "one sentence only"
    assert text.count('"') == 2, "exactly one quoted word carries the punch"
    assert "sources" in text and "love letter" in text, "setup and turn both present"
    assert 70 <= len(text) <= 115, "line sits in the tight one-read band"


def main():
    self_check(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(path)
    print(len(ENTRY))
    print(len(ENTRY.encode("utf-8")))


if __name__ == "__main__":
    main()
