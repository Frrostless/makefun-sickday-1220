"""One Line: The Funniest Excuse for Calling in Sick - entry program.

Writes one excuse of at most 160 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The
line was picked from a 20-candidate pool across six premise clusters
(self-admission with countable artifact, institutional misread, named
second actor, body-as-evidence, workplace-tool betrayal, negotiation);
five finalists are committed as successive revisions, champion last.
This revision: 2 of 5, Rosa's recovery timeline.
"""

import os

LINE = "My neighbor Rosa heard me cough once, left soup, a thermometer, and a note saying 'day 2,' and now there's a whole recovery timeline."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
