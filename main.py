"""One Line: The Funniest Excuse for Calling in Sick - entry program.

Writes one excuse of at most 160 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The
line was picked from a 20-candidate pool across six premise clusters
(self-admission with countable artifact, institutional misread, named
second actor, body-as-evidence, workplace-tool betrayal, negotiation);
five finalists are committed as successive revisions, champion last.
This revision: 1 of 5, wellness-app badge.
"""

import os

LINE = "The wellness app gave me a perfect sleep score, a readiness of 12, and a badge that says 'rest,' so I'm obeying the badge."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
