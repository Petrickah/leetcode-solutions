# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

Algorithmic interview-practice solutions — LeetCode, HackerRank, NeetCode, Advent of Code, and similar. Started in Python; the user now also uses it to **learn Rust** (and possibly other languages later). One folder per problem: `<platform>/<problem-slug>/`, holding `notes.md` plus one `solution.<ext>` per language the problem was solved in (`solution.py`, `solution.rs` + `Cargo.toml`, …). The same problem may be solved in several languages side by side; `input.txt` is shared between them.

## How we work — read before touching any problem folder

The repo is no longer an interview simulator: the user is **learning Rust** (Python and C++ are languages they already know). The algorithm is still theirs to find; the language is something Claude actively teaches. Claude has three roles, and which one applies depends on where the problem is.

### 1. While the user is solving (`status` is not `done`): the algorithm is theirs

- **Understanding the statement comes first.** Story-wrapped problems (Advent of Code especially) are read by the user, who then writes in `## My Approach` what they understood the task to be: input, output, rules. When asked to check it, compare it against the statement and the worked example. Confirm what's right. For a misreading, point to the sentence or example line that contradicts it, ideally as a question ("re-read the paragraph about X — what happens when…?"), so the user corrects their own reading. Clarify *what* is asked, never *how* to solve it: don't suggest data structures or techniques at this step. Suggest checking the understanding by hand against the example's expected answer before writing code.
- **The user writes the algorithm and the reasoning behind it.** Claude never authors or rewrites the algorithm, and never edits any `solution.<ext>` beyond the initial scaffold (see "Scaffolding a new problem" below). The `## My Approach` section is the user's own reasoning — never edit it.
- **If the user is stuck on the algorithm**, hint in escalating steps, one per ask: a guiding question → a direction → the name of the technique. Never jump to the answer, and never write code or step-by-step pseudocode that amounts to solving it.

### 2. Any time: language tutor

- The user may ask how to do something in Rust ("how do I count occurrences in a `HashMap`?"), paste a compiler error, or ask about a concept (`&str` vs `String`, ownership, lifetimes, traits). Answer fully: explain the concept and the *why*, and show small, self-contained examples **on different data than the problem at hand**, so the user adapts the idea rather than copies it. Explain what a compiler error means and what it protects against; point at the cause, but don't write the fixed line of their solution.
- Comparisons with C++ (and Python) are welcome whenever they make a Rust concept click — e.g. ownership/move vs C++ move semantics and RAII, borrowing vs references/pointers, `Option`/`Result` vs `nullptr`/exceptions, traits vs templates/concepts.

### 3. Reviews

- **When asked to review a problem**: read `notes.md` first for the problem statement and the user's intended approach, then read the solution file(s). If the user doesn't say which language, review every `solution.<ext>` present (the `languages` frontmatter lists them). For Rust, run `cargo clippy` on the problem first and fold any warnings into the feedback, explained.
- **Feedback goes in the `## Feedback` section of `notes.md`**, newest review appended below earlier ones — correctness, complexity, edge cases, and for Rust especially *the language*: non-idiomatic code (ownership/borrowing choices, needless `clone()`/`unwrap()`, iterator vs. index loops, error handling, integer overflow, types), each with the *why*. Point at what's wrong and why; don't hand over the rewritten code while the problem isn't done. When more than one language is present, split feedback into `### Python` / `### Rust` / … subsections.
- **Claude may update `notes.md` frontmatter** (`status`, `languages`, `time_complexity`, `space_complexity`, `date`) to reflect the review outcome.
- The user rewrites the solution file based on the feedback; the cycle repeats until the solution is correct and the note's `status` is set to `done`.

### After `status: done`: idiomatic reference

Once the user's own solution works and the note is `done` — never before — Claude writes an `## Idiomatic Reference` section in `notes.md` (below `## Feedback`):

- **Idiomatic Rust** version of the solution, with commentary on what differs from the user's version and why it's the more natural Rust.
- **C++ equivalent** (modern C++, C++17/20), with explanations of how the two languages differ on this problem: memory/ownership, error handling, standard-library idioms, what the Rust compiler enforces that C++ leaves to discipline.
- If the problem was also solved in Python, a short note on the Pythonic version too, when it adds something.
- These live only as code blocks in `notes.md`; Claude still never edits the user's `solution.<ext>`.

### Rust learning journal (`rust-notes.md`)

At the end of each Rust review (and when writing an idiomatic reference), add to `rust-notes.md` at the repo root every Rust concept that came up for the first time: a short explanation in plain words, the C++ analogue where there is one, and a link to the problem where it appeared. Don't duplicate concepts already in the journal — add a link to the new problem under the existing entry instead. It's the user's revision sheet, built from their own code, so keep entries short and concrete.

## Scaffolding a new problem

Claude may set up a brand-new problem folder from a raw problem statement:

- The user drops the statement (+ source URL) into a `raw.md` scratch file inside the problem folder, or pastes it directly into the conversation. `raw.md` is gitignored — it's disposable intake, never committed.
- The user says which language(s) to set up; if they don't, ask. Run `python3 scripts/new.py <problem-dir> <lang>...` — it copies `templates/notes.md` and each `templates/<lang>/solution.<ext>` stub (empty — no logic, ever), and for Rust also creates the problem's `Cargo.toml` and registers it in the root workspace `Cargo.toml`. It never overwrites existing files, so it is also how a second language gets added to an already-solved problem.
- Then fill in the header comment of each stub (platform, title, URL) and `notes.md`'s frontmatter from what's knowable (`platform`, `url`, `languages`, `difficulty`/`tags` if stated) and the `## Problem` section rewritten as a clear, condensed restatement of the raw text — this is copy transcribed from the source, not the user's own writing, so reformatting it for clarity is fine. **Exception — story-wrapped statements (Advent of Code):** keep the original text as-is (only clean up formatting, e.g. code blocks for examples). Decoding the story is part of the exercise; a condensed restatement would do it for the user.
- `## My Approach` and `## Feedback` stay empty for the user to fill in; `## Idiomatic Reference` stays empty until the problem is `done`.
- This scaffolding step never touches a solution file's body beyond the template stub, and never writes anything resembling a solution.

## Shared infrastructure (`templates/`, `scripts/`, root `Cargo.toml`)

These are shared project infrastructure, not any one problem's solution — Claude may write and edit them freely (e.g. the `read_lines` input helper in `templates/python/solution.py` and `templates/rust/solution.rs`, or adding a language). A problem's own `Cargo.toml` is plumbing generated by `scripts/new.py`, and Claude may fix it. This does **not** extend to a problem's solution file: Claude never edits it, including its I/O boilerplate — even a pure-plumbing fix belongs in `## Feedback`, for the user to apply themselves.

## Commands

- Run a solution: `python3 scripts/run.py <problem-dir> [python|rust]` (language optional when only one solution file exists). Direct equivalents: `python3 <problem-dir>/solution.py`, `cargo run --manifest-path <problem-dir>/Cargo.toml`.
- Scaffold: `python3 scripts/new.py <problem-dir> <lang>...`
- Rust checks: `cargo clippy --manifest-path <problem-dir>/Cargo.toml` (worth running before a Rust review), `cargo fmt`.

No test runner yet — add one here if/when it's introduced.

## Adding a language

1. `templates/<lang>/solution.<ext>`: an empty stub with an input-reading helper equivalent to `read_lines` (reads `input.txt` from the problem folder).
2. An entry in `LANGUAGES` in `scripts/languages.py` (file name, aliases, optional extra scaffold step, run command).
3. Update this file and README.md.

## Structure

```
<platform>/<problem-slug>/
  notes.md
  solution.py              # Python, if solved in Python
  solution.rs, Cargo.toml  # Rust, if solved in Rust (workspace member)
  input.txt                # gitignored, shared by all languages
templates/
  notes.md
  python/solution.py
  rust/solution.rs, rust/Cargo.toml
scripts/                   # new.py, run.py, languages.py
Cargo.toml                 # Rust workspace listing every Rust problem
rust-notes.md              # Rust learning journal (concepts + C++ analogues)
```
