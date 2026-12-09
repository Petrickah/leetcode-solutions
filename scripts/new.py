"""Scaffold a problem folder for one or more languages.

    python3 scripts/new.py <problem-dir> <lang> [<lang> ...]

Never overwrites an existing file, so it is safe to re-run on an existing
problem to add another language (e.g. a Rust version of a Python solve)."""

import shutil
import sys
from pathlib import Path

from languages import LANGUAGES, TEMPLATES, resolve


def copy_if_missing(src: Path, dst: Path) -> None:
    if dst.exists():
        print(f"  keep    {dst}")
    else:
        shutil.copy(src, dst)
        print(f"  create  {dst}")


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    problem = Path(sys.argv[1])
    problem.mkdir(parents=True, exist_ok=True)
    copy_if_missing(TEMPLATES / "notes.md", problem / "notes.md")
    for lang in map(resolve, sys.argv[2:]):
        filename, _, extra, _ = LANGUAGES[lang]
        copy_if_missing(TEMPLATES / lang / filename, problem / filename)
        if extra:
            extra(problem)
    print("Remember to list the language(s) under `languages:` in notes.md.")


if __name__ == "__main__":
    main()
