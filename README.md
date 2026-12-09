# LeetCode Solutions

## Overview

Personal collection of algorithm and data-structure solutions for coding-interview practice — problems from LeetCode, HackerRank, NeetCode, Advent of Code, and similar sources. Every problem gets its own folder with one solution per language (Python, Rust, …) and an Obsidian-style Markdown note documenting the problem and the approach. Besides interview practice, it's also how I'm learning Rust.

## Structure

```
<platform>/<problem-slug>/
  notes.md
  solution.py              # Python
  solution.rs + Cargo.toml # Rust
  input.txt                # gitignored, shared
```

Platform folders are lowercase: `leetcode/`, `hackerrank/`, `neetcode/`, `aoc/<year>/day<NN>/`, etc.

Templates live in [templates/](templates/) (`notes.md` plus one folder per language). Scaffold a problem with:

```
python3 scripts/new.py <platform>/<problem-slug> rust        # or: python, or both
```

Re-running it with another language adds that language next to the existing solution without overwriting anything. Rust problems are registered as members of the root Cargo workspace, so rust-analyzer works in all of them.

## Setup

- Python 3.x, standard library only unless a specific problem needs a package — any such dependency is noted in that problem's `notes.md`.
- Rust via [rustup](https://rustup.rs) (edition 2024), `std` only by default.
- Adding another language: see "Adding a language" in [CLAUDE.md](CLAUDE.md).

## Usage

```
python3 scripts/run.py <platform>/<problem-slug>           # only one language present
python3 scripts/run.py <platform>/<problem-slug> rust      # pick one
```

## Workflow

1. **New problem**: I drop the raw problem statement (+ URL) into a `raw.md` scratch file in the problem folder (gitignored, disposable), or paste it into the conversation. Claude scaffolds the solution stub(s) for the language(s) I pick and `notes.md` (frontmatter filled in, `## Problem` condensed from the raw text).
2. I write the algorithm in the solution file and my reasoning in `notes.md`'s `## My Approach` section.
3. Claude reviews both files and adds feedback under the `## Feedback` section of `notes.md` (correctness, complexity, edge cases, style) and updates the note's frontmatter (status, complexity, date). Claude never writes or rewrites the algorithm.
4. I revise the solution myself based on the feedback. Repeat until `status: done`.
