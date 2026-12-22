"""Write one funny line spoken by the mosquito that found you at 3 a.m.

The competition gate reads /output/entry.txt and requires UTF-8 text of
1 to 100 characters. The line names the time, the place in the room, and
the bite spot. ENTRY_OUTPUT overrides the destination so the entry can be
tested locally without touching /output; the grader runs with no override
and gets the default path.
"""

import os

LINE = (
    "3:12 a.m., by the nightstand charger, I bit your left earlobe — "
    "five stars, would haunt again."
)


def validate(line: str) -> str:
    """Fail loudly rather than ship a line the gate or judge would reject.

    The brief requires the time, the place in the room, and the bite spot,
    so check all three are still present after any future edit.
    """
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > 100:
        raise ValueError(f"entry is {len(cleaned)} characters; limit is 100")
    for required in ("3:12 a.m.", "nightstand charger", "left earlobe"):
        if required not in cleaned:
            raise ValueError(f"entry is missing required detail: {required}")
    return cleaned


def main() -> None:
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(destination)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(validate(LINE) + "\n")
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
