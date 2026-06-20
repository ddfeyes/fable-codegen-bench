# Problem: full text justification

Implement, in a file `solution.py`:

```python
def justify(words: list[str], width: int) -> list[str]:
    ...
```

Pack words into lines of EXACTLY `width` characters, fully justified:
- Greedy: put as many words on a line as fit. Words on a line are separated by at least one space; a line of `k` words needs at least `k-1` spaces. A word can be added while `current_chars + current_word_count + len(new_word) <= width`.
- For a line that is **not the last** and has **more than one word**: distribute the extra spaces as evenly as possible between words; if they don't divide evenly, the **leftmost gaps get one more space**. The line must be exactly `width` chars.
- For a line with **exactly one word**, or for the **last line**: left-justify (single space between words on the last line) and pad the right with spaces to reach `width`.
- Each returned line is exactly `width` characters.
- Validation: `width` must be an `int >= 1`, else raise `ValueError`. If any word is longer than `width`, raise `ValueError`. Empty `words` → `[]`.

Public examples (these must pass):
```python
assert justify(["This","is","an","example","of","text","justification."], 16) == \
    ["This    is    an", "example  of text", "justification.  "]
assert justify(["What","must","be","acknowledgment","shall","be"], 16) == \
    ["What   must   be", "acknowledgment  ", "shall be        "]
assert justify([], 5) == []
```
