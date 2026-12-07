"""Entry for make.fun: Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text to /output/entry.txt (or ./output/entry.txt
when /output is not available, e.g. a local run): the cat's name and the
real reason behind it.
"""

import os

LINE = (
    "Biscuit \u2014 he kneads my belly every morning at 5 a.m. "
    "like he's baking bread, so that's what we called him."
)


def _output_path() -> str:
    """Pick the grader's /output when writable, else a local ./output.

    The sealed scorer reads /output/entry.txt; on a local run /output may
    not exist or may not be writable, so fall back instead of crashing.
    """
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-test")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("")
            os.remove(probe)
            return os.path.join(candidate, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable output directory found")


def _validate(line: str) -> str:
    """Enforce the gate: one line of UTF-8 text, 1-280 chars, non-blank."""
    line = line.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > 280:
        raise ValueError(f"entry is {len(line)} chars, over the 280 limit")
    line.encode("utf-8")  # fail loudly on non-UTF-8 text
    return line


def main() -> None:
    line = _validate(LINE)
    path = _output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
