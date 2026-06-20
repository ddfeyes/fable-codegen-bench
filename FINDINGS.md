# Findings

This benchmark was built to answer one question empirically: **where does single-shot frontier
code generation actually break?** Two architecturally different frontier engines were run
one-shot on each problem and graded by the execution oracles in this repo (differential
fuzzing against a hidden reference, a stdlib JSON oracle, and a performance/time-budget gate).

## 1. Well-specified function-level problems saturate

Across arithmetic, performance, the JSON parser, and the stateful transaction engine, one-shot
frontier solutions were correct on **every** generated input (tens of thousands per problem,
including the time-budget gate — both engines independently chose efficient algorithms, no
TLE). At this scale, extra generation rounds buy nothing.

## 2. The only function-level "breaks" were spec ambiguities, not bugs

On the adversarial twists, no algorithmic errors surfaced. The few divergences were all at
**under-specified corners** — e.g. whether a leading unary `+` is accepted, or how chained
unary minus parses. One engine resolved them permissively, the other strictly; neither was
"wrong," the spec was silent. (Cross-engine differential testing is exactly what surfaces these
for an explicit decision.)

## 3. A compositional task broke a frontier model one-shot

The `mini_lisp` interpreter is where single-shot frontier generation genuinely failed:

- One engine shipped an interpreter that **crashed on the spec's own pinned example**
  `((lambda (x) (* x x)) 6)` with `TypeError: unhashable type: 'list'`, and diverged from the
  reference on **2314 / 8000** random programs — every application whose operator is a compound
  expression (an anonymous lambda). Root cause: it dispatched operators with `head in {set}`
  *before* checking that the operator was a symbol, hashing a list.
- The other engine was correct: passed all pinned examples and **0 / 8000** divergences.

It took an interpreter — first-class functions + lexical scope + parsing — to get there.
Function-level and even stateful-integration code were solved one-shot; the interpreter was not.

## Takeaway

The headroom for "perfect code generation" is not at the function level (already solved) but at
**compositional scale**, and the two frontier engines failed **differently** there — which is
the practical case for running two architecturally distinct models and gating on their
agreement (a divergence is a flag) rather than trusting either alone. The oracles in this repo
are how you turn that from an assertion into a measurement.
