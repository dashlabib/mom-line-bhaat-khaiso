#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun bounty entry.

Writes one line to /output/entry.txt: the sentence my mom repeats most
often, word for word the way she says it — "Bhaat khaiso?" ("Have you eaten
rice?"), before "hello" on every single phone call, followed by her
diagnosis that I am somehow getting thin while still chewing.

Deterministic: the output is a constant string, byte-identical on every run.
"""

import os

LINE = "Bhaat khaiso? \u2014 before \"hello\" on every call, then she asks why I\u2019m so thin while I\u2019m still chewing."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
