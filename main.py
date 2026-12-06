"""Machine-Written Warning Labels, One Line Each (v2).

Writes a single-sentence product warning label, in the voice of an AI
that has clearly been watching its humans, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: the line is a fixed string. No randomness, no network,
no third-party imports -- Python standard library only.
"""

import os

# The joke: a smart speaker filing an honest complaint. The human keeps
# asking for "something good" and keeps skipping it within seconds --
# the machine has the receipts, and the punchline lands on the human,
# not the device.
# Why it lands: the label format promises a safety hazard, but the
# hazard is the listener's own taste -- "89 times" is the machine's
# receipt, and "ten seconds" is the verdict on every single request.
LINE = (
    "WARNING: This speaker has heard you say 'play something good' 89 times, "
    "and your definition of good has yet to survive the first ten seconds."
)


def main() -> None:
    # Sealed-gate guard: UTF-8 text, 1-200 characters, not only whitespace,
    # one sentence on a single line. Refuse to write anything invalid.
    if not LINE or not LINE.strip():
        raise SystemExit("entry must not be blank")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(LINE)}")
    if not LINE.rstrip().endswith((".", "!", "?")):
        raise SystemExit("entry must be a single sentence ending in punctuation")
    # One sentence means exactly one sentence-terminating mark at the end
    # (the "89" and the quoted phrase carry no terminators, so a stray
    # extra period anywhere else would be a second sentence in disguise).
    if sum(LINE.count(mark) for mark in ".!?") != 1:
        raise SystemExit("entry must contain exactly one sentence")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
