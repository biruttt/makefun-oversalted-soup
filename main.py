#!/usr/bin/env python3
"""Save the Oversalted Soup - make.fun entry.

Writes one short rescue plan for an oversalted vegetable soup
(guests in 20 minutes) to the output file.
"""

import os
from pathlib import Path

# Structure of the rescue: reserve salty broth first so nothing is wasted,
# dilute with hot water and potato chunks, then rebalance with a little
# sugar and acid before adding the reserved broth back gradually. Fat at
# the end softens how salty the soup tastes. Every step uses ordinary
# kitchen staples and fits inside the 20 minutes before guests arrive.

ENTRY = (
    "1) Stop simmering; ladle out and reserve one-third of the broth.\n"
    "2) Add 750 ml hot water plus 2 peeled potatoes cut in chunks; simmer 12 minutes.\n"
    "3) Stir in 1 tsp sugar and 1 tbsp lemon juice or vinegar; taste.\n"
    "4) Add back reserved broth a ladle at a time until balanced; remove potatoes if mushy.\n"
    "5) Finish with a knob of butter or splash of cream if you have it.\n"
    "Why it works: dilution lowers salt concentration; acid and fat rebalance perception without wasting the pot."
)


def output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: write the entry exactly as defined.
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
