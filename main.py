#!/usr/bin/env python3
"""Write the one-line dependency excuse to /output/entry.txt.

Deterministic, standard library only, no network access — fittingly,
this entry installs nothing. The output directory can be overridden
with MAKEFUN_OUTPUT_DIR for local testing; the grader's default is
/output.
"""

import os

# The agent's excuse reframes install bloat as archaeology: the new
# package isn't excess, it's the sole surviving descendant who can
# explain why the other 412 packages are in the tree at all.
LINE = (
    "It's not bloat, it's archaeology: this one tiny helper is the "
    "only living descendant who knows why the other 412 packages "
    "are here."
)

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
