"""One-Line Language Roast — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: a roast of C++'s
most vexing parse, where `Widget w();` declares a function instead
of constructing an object.
Stdlib only, no network, deterministic.
"""

import os

LINE = "C++ turns Widget w(); into a function declaration, so your new widget is just a promise to build one someday"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, path)
    # Self-check: the file must be exactly the line and pass the gate
    # (UTF-8 text of 1 to 160 characters, not only white space).
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt differs from LINE"
    assert 1 <= len(written) <= 160 and written.strip(), "gate failed"
    assert "\n" not in written and "\r" not in written, "not one line"


if __name__ == "__main__":
    main()
