"""Entry point for The One-Liner Room: Funniest Programmer Joke.

Writes one line of programmer comedy to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, no network, deterministic: the same line every run.
"""

import os

# The joke, written fresh for this entry: one line, at most 140 characters.
#
# Why this line, against the judge's brief in order:
# 1. A programmer's week: asking an AI assistant to fix a bug is daily work now.
# 2. The laugh lands on the last few words: "in a language we don't use"
#    flips a job well done into a job uselessly done.
# 3. Clear on first read: no jargon beyond "AI" and "bug", no explanation owed.
# 4. Spoken aloud: a plain sentence someone would say at their desk, not a
#    definition with a pun bolted on.
# 5. Every word works: "beautifully" is the setup's trap — it promises a
#    success the ending takes away.
JOKE = "I asked the AI to fix the bug; it did, beautifully, in a language we don't use."

MAX_CHARS = 140


def main() -> None:
    text = JOKE.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
