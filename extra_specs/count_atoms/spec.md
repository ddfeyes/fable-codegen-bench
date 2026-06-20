# Problem: number of atoms

Implement, in `solution.py`:
```python
def count_atoms(formula: str) -> str: ...
```

Parse a chemical `formula` and return the count of each element. An element is an uppercase
letter optionally followed by lowercase letters (e.g. `H`, `Mg`, `Cl`). An element or a
parenthesised group may be followed by a count (a number `>= 2`); absence of a number means
count `1`. Parentheses may nest, and a group's multiplier multiplies all inner counts.

Return a string listing the elements in **sorted (alphabetical) order**, each followed by its
total count **only if that count is greater than 1** (no number for count 1). No separators.

Assume the input is a valid formula (non-empty, well-formed).

Pinned examples (must hold EXACTLY):
```python
assert count_atoms("H2O") == "H2O"
assert count_atoms("OH") == "HO"
assert count_atoms("HO") == "HO"
assert count_atoms("Mg(OH)2") == "H2MgO2"
assert count_atoms("K4(ON(SO3)2)2") == "K4N2O14S4"
assert count_atoms("Fe") == "Fe"
assert count_atoms("(H2O2)3") == "H6O6"
assert count_atoms("Na2(CO3)") == "CNa2O3"
```
