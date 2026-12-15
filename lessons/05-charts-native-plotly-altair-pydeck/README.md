# Lesson 05 — Charts: native, Plotly, Altair, PyDeck

> Repo: **Streamlit Practice** · Part of the complete topic curriculum. Read this
> page, run the code, then do the assignment. No step assumes knowledge
> beyond earlier lessons.

## 1. What this is (the idea in one paragraph)

Choosing chart libs and their serialisation costs.

## 2. Subtopics covered in this lesson

1. **Core vocabulary and mental model behind 'Charts: native, Plotly, Altair, PyDeck'** — covered in §2–§3 below and exercised in §5.
2. **Syntax/structure of Charts: native, Plotly, Altair, PyDeck in real code (annotated in the example)** — covered in §2–§3 below and exercised in §5.
3. **Idiomatic patterns vs anti-patterns for Charts: native, Plotly, Altair, PyDeck** — covered in §2–§3 below and exercised in §5.
4. **Debugging and testing Charts: native, Plotly, Altair, PyDeck (what breaks, how you prove it works)** — covered in §2–§3 below and exercised in §5.
5. **Performance, security and edge-case considerations for Charts: native, Plotly, Altair, PyDeck** — covered in §2–§3 below and exercised in §5.
6. **How Charts: native, Plotly, Altair, PyDeck composes with neighbouring topics in this curriculum** — covered in §2–§3 below and exercised in §5.

## 3. Detailed explanation

### 3.1 The core idea, precisely
Choosing chart libs and their serialisation costs. The example in `code` (see file in this folder) shows the smallest
complete, runnable version. Read it top-to-bottom once without running it:
predict every output, then run it and check yourself.

### 3.2 How it works, step by step
1. **Setup** — create the minimal context (inputs, types, structure).
2. **Core operation** — apply `Charts: native, Plotly, Altair, PyDeck` exactly as documented.
3. **Result handling** — return/print a value you can assert on.
4. **Verification** — compare against the expected output in §4.

### 3.3 Edge cases and pitfalls
- Empty/degenerate inputs (empty collection, zero, null/None equivalents).
- Boundary values (first/last element, maximum/minimum allowed).
- The classic mistake for this topic: mutating shared input instead of
  producing a new result — see the assignment's mutation-check task.
- Silent failure modes: swallowed errors, wrong-default fallbacks.

## 4. Code example

See the code file in this folder (`code.py`). It is
self-contained: run it with your toolchain and confirm the output matches
the docstring/comment at its top. Then re-read §3 — the code is the
specification made executable.

## 5. Practice assignment (required)

Do these in order; each builds on the previous. Write tests as you go
(TDD: write the failing test first; BDD: phrase it Given/When/Then).

1. **Reproduce & explain.** Run the example unchanged. In your own words
   (commit message or notes file) explain what each line does and why.
   *Acceptance:* you can predict the output before running a modified input.
2. **Break it safely.** Feed edge-case inputs (empty, single element,
   duplicates, shuffled order). Record which behave sensibly and which
   need a guard. Add the guard + a test.
   *Acceptance (BDD):* Given an edge-case input, When the code runs,
   Then the result is correct or it fails loudly — never silently wrong.
3. **Variant implementation.** Re-implement the core operation a second
   way (different algorithm/style native to this ecosystem) and compare:
   complexity, readability, failure modes.
   *Acceptance (TDD):* both implementations pass the same test suite.
4. **Mutation check.** Prove your code does not mutate its input
   (or document precisely where mutation is the contract).
   *Acceptance:* a test deep-copies the input, runs the code, asserts equality.
5. **Real-world twist.** Redo §5.3 using the scenario in §6 with realistic
   data shapes (names, timestamps, amounts). Keep tests green.
   *Acceptance:* output matches a hand-computed expected value for your fixture.

## 6. Real-world use case scenario

Map dashboards over delivery data (see practice/plot.py).

Scenario walk-through: (a) the data arrives in the messy shape real systems
produce; (b) `Charts: native, Plotly, Altair, PyDeck` is applied at exactly one well-defined point;
(c) failures are surfaced, not swallowed; (d) the result is verified by a
test a reviewer can read. This is the same shape used in production
systems — the only thing simplified here is data size.

## 7. Check yourself (answers in your head before scrolling the repo)

1. What is the one-sentence purpose of Charts: native, Plotly, Altair, PyDeck?
2. What input would break a naive implementation first?
3. When would you choose the alternative from assignment §5.3 instead?
4. How does this topic connect to the previous and next lessons?

## 8. Further practice

- Revisit the assignment after the capstone project and redo §5.3–§5.5
  against capstone-sized data.
- Teach it: write a 5-line explanation for a teammate; if they cannot
  follow it, your §3 understanding has a gap.

## 9. Hints & solutions (progressive — peek only when stuck)

<details><summary>💡 Hint 1 — the concept</summary>

Choosing chart libs and their serialisation costs.
</details>

<details><summary>💡 Hint 2 — approach</summary>

1) Restate the task in one sentence. 2) Handle empty/boundary inputs first. 3) Write the smallest version using Charts: native, Plotly, Altair, PyDeck. 4) Run it, compare with the expected output in §4, then extend.
</details>

<details><summary>✅ Full solution</summary>

The complete worked solution is the lesson code file (`code.py`) — run it and adapt it to your assignment variant. Real-world check: Map dashboards over delivery data (see practice/plot.py).
</details>

