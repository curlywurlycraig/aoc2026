---
name: daily-idris
description: Generate a spoiler-free Idris 2 tutorial, syntax cheatsheet, cumulative refresher and unrelated exercises for a specified Advent of Code day and part. Use when preparing or reviewing a daily lesson, never to solve the puzzle.
---

# Daily Idris tutor

Read the root AGENTS.md first; its no-spoiler contract is binding.

## Inputs and context

Accept year, day and part. Default to 2026 and Part One; if day is omitted, use the current released event day when unambiguous, otherwise ask. Read `learning/progress.md` and relevant previous lesson summaries. Obtain only the requested official statement from `https://adventofcode.com/<year>/day/<day>`. If unavailable, ask for the statement or create a clearly labelled general refresher; do not invent puzzle content or retrieve solutions. Avoid viewing Part Two when preparing Part One; if both appear in the same response, do not use Part Two content.

## Select material

Privately identify broad language prerequisites without publishing a puzzle strategy. Choose two to four manageable concepts, building on the learning record. Include at most one substantial new dependent-type concept unless the learner requests more. If selecting a very specific concept would reveal an approach, teach a broader set of alternatives instead. Include a brief distinction between ordinary functional and dependent-type approaches where pedagogically useful. Do not present either as the correct approach to the puzzle.

## Deliverables

Write to `lessons/dayNN/part1/` or `part2/` (for a different year use `lessons/YYYY/dayNN/partN/`). Preserve the learner's notes; do not overwrite existing lessons without permission.

- `tutorial.md`: learning goals, prerequisite refresher, step-by-step explanations, unrelated examples, annotated signatures, REPL experiments and expected results. Explain what each new syntax construct means. Aim for 20–35 minutes of study, with optional depth clearly separated.
- `cheatsheet.md`: compact syntax and API reference with imports, signatures, one tiny example per construct, and common compiler errors. Include relevant earlier concepts, not a whole language manual.
- `refresher.md`: 3–5 retrieval questions on previously introduced material (or foundational questions on Day One), plus short conceptual explanations below a clear answer divider. Do not assume competence unless the learner has reported it.
- `exercises.md`: 2–3 unrelated tasks with increasing difficulty, clear expected behavior and optional hints separated from the exercises. No worked answers by default; offer to discuss the learner's attempts. Include one type-level experiment when appropriate, such as predicting whether an unrelated expression type-checks.
- Optional `examples/`: standalone compilable `.idr` modules that match the tutorial and contain no puzzle code. Use matching module/file names. Do not place these in `src/`.
- `summary.md`: concepts introduced, prerequisites, references and verification status; no puzzle analysis or strategy.

## Accuracy and spoiler review

Use Idris 2, not Idris 1 or Haskell syntax. Consult official language docs and installed APIs. Check standalone examples with `idris2 --check` from the appropriate directory when the compiler is available, and run examples where useful. Report exactly what was checked. If unavailable, label examples unverified. Do not use unsafe proof escapes such as `believe_me` as teaching shortcuts.

Before saving, ask: could a learner transplant this example, signature, invariant, or exercise into the puzzle and have most of the solution? Would this lesson reveal a key insight just by naming it? If so, replace the material with broader or more distant examples. Never publish your private puzzle analysis.

Update the learning log with material introduced, not presumed mastery. End with links or paths to the lesson, suggested reading order, estimated study time, and verification limitations. Do not append a puzzle hint unless explicitly requested.
