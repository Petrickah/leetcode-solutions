//! AoC - Dusty Shed
//! https://adventofcode.com/2026/day/1

use std::fs;
use std::path::Path;

/// Reads `filename` from this problem's folder (next to Cargo.toml) and
/// returns its stripped, non-empty lines — the Rust twin of the Python
/// template's `read_lines` decorator.
fn read_lines(filename: &str) -> Vec<String> {
    let path = Path::new(env!("CARGO_MANIFEST_DIR")).join(filename);
    fs::read_to_string(&path)
        .unwrap_or_else(|err| panic!("cannot read {}: {err}", path.display()))
        .lines()
        .map(str::trim)
        .filter(|line| !line.is_empty())
        .map(String::from)
        .collect()
}

// Change the return type to whatever the problem asks for.
fn solve(_lines: &[String]) -> i64 {
    todo!()
}

fn main() {
    let lines = read_lines("input.txt");
    println!("{}", solve(&lines));
}
