"""make.fun entry: Your Mom's Most Repeated Line.

Writes one line, the sentence the entrant's mom has repeated ten
thousand times, to /output/entry.txt.
"""

import os

ENTRY = "Eat it while it's hot, the rice is getting cold — I said it when you were seven, I say it now, and I'll say it when you're seventy."

LIMIT = 200


def run() -> None:
    # The gate counts every character, so strip before measuring.
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry must be 1-{LIMIT} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()
