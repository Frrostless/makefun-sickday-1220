"""One Line: The Funniest Excuse for Calling in Sick - entry program.

Writes one excuse of at most 160 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The
line was picked from a 20-candidate pool across six premise clusters
(self-admission with countable artifact, institutional misread, named
second actor, body-as-evidence, workplace-tool betrayal, negotiation);
five finalists are committed as successive revisions, champion last.
This revision: 4 of 5, fake cough, 14 tissues.
"""

import os

LINE = "I faked a cough on the 8 a.m. call, my throat took it seriously, and by 9 I had a real one plus 14 tissues of evidence."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
