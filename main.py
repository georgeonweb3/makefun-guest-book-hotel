#!/usr/bin/env python3
"""Guest-book review emitter for the dream-hotel make.fun lane.

Writes one fixed customer review to entry.txt in the output
directory make.fun provides. The review is the winner of a
36-candidate tournament scored against the judge's five criteria
in order (dream-hotel review with a verdict, deadpan humour,
human-typed voice, hotel-particular dream details, ends on its
strongest line), then rewritten in an extra-mile pass that tied
every complaint to the hotel's sleep-stage floor system.

Deterministic by construction: no network, no input, no clock,
no randomness. Every run writes the same bytes.
"""

import os
import sys

REVIEW = (
    "2 stars. Booked the deep-sleep floor, got put on light-sleep, "
    "next to the lift that dings every time someone in the real "
    "world rolls over. All night: ding. Ding. I complained. The "
    "light-sleep remedy is earplugs that only block sounds I like. "
    "Deep-sleep is apparently 'fully booked by people who don't "
    "have kids.' I have kids. In the dream I also had kids, awake, "
    "on my floor, asking for water. I paid \u00a3140 to dream about "
    "being woken up. Refund. Now."
)

MIN_CHARS = 1
MAX_CHARS = 500

# Invisible characters that could smuggle hidden content past a
# reader or split the review in tools that honour them: Unicode
# line/paragraph separators, zero-width and format characters,
# and the byte-order mark. A review carrying any of these is not
# the plain text it appears to be, so the gate rejects it.
INVISIBLE_CHARS = {
    "\u2028": "Unicode line separator U+2028",
    "\u2029": "Unicode paragraph separator U+2029",
    "\u200b": "zero-width space U+200B",
    "\u200c": "zero-width non-joiner U+200C",
    "\u200d": "zero-width joiner U+200D",
    "\u2060": "word joiner U+2060 (zero-width)",
    "\u180e": "Mongolian vowel separator U+180E (zero-width)",
    "\ufeff": "zero-width no-break space / BOM U+FEFF",
}


def _is_control(ch):
    """True for C0/C1 control characters and DEL, tab excepted.

    Tab is ordinary in-line whitespace. Everything else below
    U+0020, plus DEL (U+007F) and the C1 range U+0080..U+009F
    (which includes NEL, U+0085), can act as a line break or
    vanish in some text tools, so none of it belongs in a review
    that must read exactly as judged.
    """
    if ch == "\t":
        return False
    return ord(ch) < 0x20 or 0x7F <= ord(ch) <= 0x9F


def check_review(text):
    """Return None if the text passes the gate, else the reason.

    The sealed gate for this lane: UTF-8 text of 1 to 500
    characters, not only white space. The checks below mirror it
    and add two hygiene rules a review file should keep: no NUL
    bytes, and no leading or trailing blank lines that would make
    the judged text differ from the text on the page.
    """
    if not text:
        return "review is empty"
    if not text.strip():
        return "review is only whitespace"
    if "\x00" in text:
        return "review contains a NUL byte"
    for ch in text:
        if ch in INVISIBLE_CHARS:
            return f"review contains {INVISIBLE_CHARS[ch]}"
        if _is_control(ch):
            return f"review contains control character U+{ord(ch):04X}"
    if text != text.strip():
        return "review has leading or trailing whitespace"
    count = len(text)
    if count < MIN_CHARS:
        return f"review is {count} chars, under the {MIN_CHARS}-char gate"
    if count > MAX_CHARS:
        return f"review is {count} chars, over the {MAX_CHARS}-char gate"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"review is not encodable as UTF-8: {exc}"
    return None


def output_path():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if base:
        return os.path.join(base, "entry.txt")
    return os.path.join("/output", "entry.txt")


def main():
    reason = check_review(REVIEW)
    if reason is not None:
        print(f"gate failure: {reason}", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")
    print(f"wrote {path} ({len(REVIEW)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
