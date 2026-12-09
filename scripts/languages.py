"""Registry of supported languages. To add a language: create
templates/<name>/ with a `solution.<ext>` stub, then add an entry here."""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
WORKSPACE = ROOT / "Cargo.toml"


def crate_name(problem: Path) -> str:
    rel = problem.resolve().relative_to(ROOT).as_posix()
    return re.sub(r"[^a-z0-9_-]+", "-", rel.lower()).strip("-")


def register_cargo_member(problem: Path) -> None:
    rel = problem.resolve().relative_to(ROOT).as_posix()
    text = WORKSPACE.read_text()
    if f'"{rel}"' in text:
        return
    text = re.sub(r"(members = \[\n(?:.*\n)*?)(\])", rf'\1    "{rel}",\n\2', text, count=1)
    WORKSPACE.write_text(text)


def scaffold_rust(problem: Path) -> None:
    manifest = problem / "Cargo.toml"
    if not manifest.exists():
        template = (TEMPLATES / "rust" / "Cargo.toml").read_text()
        manifest.write_text(template.replace("{{name}}", crate_name(problem)))
    register_cargo_member(problem)


def run_python(problem: Path) -> int:
    return subprocess.call([sys.executable, str(problem / "solution.py")])


def run_rust(problem: Path) -> int:
    return subprocess.call(
        ["cargo", "run", "--quiet", "--manifest-path", str(problem / "Cargo.toml")]
    )


# name -> (solution file, aliases, extra scaffold step, runner)
LANGUAGES = {
    "python": ("solution.py", {"py"}, None, run_python),
    "rust": ("solution.rs", {"rs"}, scaffold_rust, run_rust),
}


def resolve(name: str) -> str:
    for lang, (_, aliases, _, _) in LANGUAGES.items():
        if name == lang or name in aliases:
            return lang
    sys.exit(f"unknown language '{name}' — known: {', '.join(LANGUAGES)}")
