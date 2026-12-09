"""Run a problem's solution.

    python3 scripts/run.py <problem-dir> [<lang>]

The language may be omitted when the folder holds only one solution file."""

import sys
from pathlib import Path

from languages import LANGUAGES, resolve


def main() -> None:
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    problem = Path(sys.argv[1])
    present = [lang for lang, (f, *_) in LANGUAGES.items() if (problem / f).exists()]
    if len(sys.argv) == 3:
        lang = resolve(sys.argv[2])
        if lang not in present:
            sys.exit(f"no {LANGUAGES[lang][0]} in {problem}")
    elif len(present) == 1:
        lang = present[0]
    else:
        found = ", ".join(present) or "none"
        sys.exit(f"pick a language for {problem} (found: {found})")
    sys.exit(LANGUAGES[lang][3](problem))


if __name__ == "__main__":
    main()
