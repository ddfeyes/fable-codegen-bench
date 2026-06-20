# fable-codegen-bench

An **execution-graded** code-generation benchmark for frontier models. No LLM judge, ever —
every problem is scored by *running* the candidate against a bundled oracle on thousands of
inputs. A problem passes only if the solution is correct on **every** generated case.

It is deliberately built to find where strong models *quietly* break: not trivia, but
**compositional** tasks (a parser, an interpreter, a stateful transaction engine) and
**adversarial twists** — familiar problems with one rule changed, so the model's strong prior
fights the precise specification.

## Categories (13 graded problems)

| category | problems | what it probes |
|---|---|---|
| `arithmetic` | calc2, fraction_to_decimal | precise integer/decimal semantics, repeating fractions |
| `adversarial_twist` | calc_floor, custom_prec_calc, intervals_halfopen, negabinary, roman_additive | spec deviates from the textbook version (floored division & modulo, all-equal operator precedence, half-open touching intervals, base −2, additive Roman `IIII`) — priors vs spec |
| `performance` | count_inversions, sum_subarray_mins, lis_length | correct **and** within a time budget on large N (catches correct-but-O(n²)) |
| `stateful` | txn_db | nested-transaction in-memory KV store (BEGIN/COMMIT/ROLLBACK, value-count view) |
| `interpreter` | mini_lisp | tokenizer + S-expr parser + evaluator with lexical-scope closures, `let`, `lambda`, recursion |
| `parser` | json_parse | a from-scratch JSON parser graded against the stdlib `json.loads` |

Plus `extra_specs/` — additional problem statements (standard calc/intervals/roman/wildcard,
LeetCode-hard, atoi, …) with **no bundled oracle**; use them spec-only, or grade them
differentially against a second model's output.

## Oracle types (how grading works)

- **differential** — the candidate is run against a *hidden* reference implementation on
  thousands of seeded random inputs (from each problem's `gen.py`). Agreement = both raise the
  same way *or* both return equal. PASS iff **0 divergences**. Catches subtle logic bugs that a
  handful of example tests miss.
- **json** — the candidate `parse_json` is compared to the stdlib `json.loads` with strict,
  type-aware equality (`bool ≠ int`, `int ≠ float`, NaN handling) over thousands of documents.
- **perf** — correctness on small inputs **plus** correctness *and* a wall-clock budget on a
  large input, run in a subprocess with a hard timeout. A correct but too-slow solution FAILS.

## Usage

```bash
# 1. For each problem, read problems/<id>/spec.md and have your model write a solution
#    that defines the function named in the spec. Save it as solutions/<id>.py
mkdir solutions
# ... solutions/mini_lisp.py, solutions/calc_floor.py, ...

# 2. Grade (Python 3.8+, stdlib only — no install needed)
python run_bench.py --solutions solutions

# one problem, or list them
python run_bench.py --solutions solutions --problem mini_lisp
python run_bench.py --list
```

Example output:
```
  [PASS] calc_floor           adversarial_twist  0 divergence(s)/10681
  [FAIL] mini_lisp            interpreter        2314 divergence(s)/8000
  [PASS] count_inversions     performance        small=True big=True within_budget=True secs=0.56
=== pass@1 = 12/13 = 92.3% ===
```

Each `solutions/<id>.py` must define the exact function from that problem's `spec.md`
(`calc`, `merge`, `to_roman`, `to_negabinary`, `run`, `lisp_eval`, `parse_json`,
`count_inversions`, …). Grading is fully deterministic (fixed seed).

## Important caveats (read these)

- **Contamination:** publishing the references and specs means they can leak into future
  training sets. The adversarial-twist problems are original (not standard textbook variants),
  which is the point — but once public, treat repeated high scores with healthy skepticism. For
  a clean read, re-twist the rules yourself.
- **The reference is the ground truth.** Every `differential` problem bundles a validated
  `reference.py`; the benchmark trusts it. They are tested (see below) but not infallible.
- **Python only.** Solutions are graded as Python 3.

## Provenance

Built while probing how near-perfect frontier single-shot code generation really is. Headline
finding: well-specified *function-level* problems saturate (frontier models are essentially
perfect one-shot), but a **compositional** task broke a frontier model — its one-shot mini-Lisp
interpreter crashed on the spec's own example and diverged on ~29% of random programs, while the
other engine was correct. See [FINDINGS.md](FINDINGS.md).

## License

MIT — see [LICENSE](LICENSE).
