# Problem: integer to English words

Implement, in `solution.py`:
```python
def number_to_words(n: int) -> str: ...
```

Convert a non-negative integer `n` (`0 <= n <= 2**31 - 1`) to its English-words
representation. Words are capitalized as below and separated by single spaces, with **no
leading/trailing spaces and no double spaces**. Use scale words `Thousand`, `Million`,
`Billion`. Do not use the word "and". If `n < 0` or `n > 2**31 - 1`, raise `ValueError`.

Pinned examples (must hold EXACTLY):
```python
assert number_to_words(0) == "Zero"
assert number_to_words(1) == "One"
assert number_to_words(13) == "Thirteen"
assert number_to_words(20) == "Twenty"
assert number_to_words(123) == "One Hundred Twenty Three"
assert number_to_words(100) == "One Hundred"
assert number_to_words(12345) == "Twelve Thousand Three Hundred Forty Five"
assert number_to_words(1000000) == "One Million"
assert number_to_words(1234567) == "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
assert number_to_words(1000010) == "One Million Ten"
assert number_to_words(2147483647) == "Two Billion One Hundred Forty Seven Million Four Hundred Eighty Three Thousand Six Hundred Forty Seven"
```
