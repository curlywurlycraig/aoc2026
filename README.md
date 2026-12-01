# Advent of Idris 2026

An Advent of Code learning project for Idris 2 and dependent types. AI teaches; I solve. A missed puzzle is fine. Understanding something new is the win.

## Getting started (macOS)

With Homebrew installed:

```sh
brew install idris2
idris2 --version
mkdir -p src lessons learning inputs
```

For Linux or other installation routes, see the [official installation guide](https://github.com/idris-lang/Idris2/blob/main/INSTALL.md). Start with the standard libraries; add Pack or editor tooling only when useful.

Create `src/Main.idr` yourself as a smoke test:

```idris
module Main

main : IO ()
main = putStrLn "Hello, Idris!"
```

From the repository root:

```sh
idris2 src/Main.idr
```

In the REPL, enter `:t main`, `:exec main`, then `:q`. To compile and run:

```sh
idris2 src/Main.idr -o hello
./build/exec/hello
```

You can work with individual modules initially. When shared modules become useful, run `idris2 --init` to create a package interactively; use `src` as the source directory, then `idris2 --build <package>.ipkg` with your actual package filename. No framework is needed.

## Repository layout

```text
AGENTS.md                         # Permanent tutoring contract
README.md                         # This guide
.agents/skills/daily-idris/SKILL.md # Daily lesson workflow
learning/progress.md              # Learning history
lessons/day01/                    # AI-authored teaching material
src/Day01.idr                     # My own solution
inputs/                           # My private puzzle inputs (ignored)
```

## Daily routine

1. Read the official puzzle at https://adventofcode.com/2026.
2. Open Codex at the repository root. Ask `$daily-idris 2026 day 1 part 1` (change day and part as needed). If automatic skill discovery is unavailable, explicitly ask it to follow `.agents/skills/daily-idris/SKILL.md`.
3. Read the tutorial, type the examples myself, experiment in the REPL, then attempt the unrelated exercises. Keep the cheatsheet nearby while solving.
4. Write my solution in `src/DayNN.idr`. Ask for explanations of syntax, types and errors when stuck, not implementation.
5. When Part Two is unlocked, request a separate lesson only if needed. At the end, tell the tutor what clicked and what didn't so it can update the learning record.

Example prompts:

- `Explain this compiler error without fixing my code.`
- `Teach me how to inspect the type of a hole in a separate example.`
- `Quiz me on yesterday's concepts, one question at a time.`
- `Give me one conceptual hint, without suggesting a puzzle algorithm.`
- `Update my learning log: I understand Maybe but am still confused by implicit arguments.`

## Learning roadmap

This is a flexible progression, not a fixed calendar. Each puzzle determines which topics are worth reviewing, subject to the no-spoiler contract.

- Foundations: expressions, function signatures, pattern matching, recursion, List, Maybe, Either, IO, imports and the REPL.
- Type-driven programming: algebraic data types, polymorphism, typed holes, totality, explicit and implicit arguments.
- Dependent types: Nat as an index, Vect, Fin, indexed families, dependent function types and relationships between values and types.
- Proofs and practical boundaries: equality, Refl, rewriting, Dec, dependent pairs, validating runtime input before constructing indexed values, and proof erasure/multiplicities when relevant.

## References

- [Idris 2 documentation](https://idris2.readthedocs.io/en/latest/)
- [Official standard library API](https://idris-lang.org/Idris2/)
- [Idris 2 community tutorial](https://idris-community.github.io/idris2-tutorial/)
- [Advent of Code](https://adventofcode.com/)

The agent may consult documentation, but should never retrieve puzzle solutions. Keep personal inputs, credentials and build outputs out of Git. Do not commit copied puzzle statements.
