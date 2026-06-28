# Set 2 - Answer Key

Same difficulty as Set 1, just longer snippets. Look here only after you have genuinely tried.
For predict-output, the outputs below are the program's actual printed output, line for line.

---

## 01_predict_output.py

**Q1**
```
apple: $3
bread: $2
milk: $4
Total: $9
```
We walk both lists by the same index `i`. Each pass prints one item and adds its price to `total`. After the loop, `total` is `3 + 2 + 4 = 9`.

**Q2**
```
OEOEOE
6
```
For each number we add `"E"` if it is even, `"O"` if it is odd. The numbers `1,2,3,4,5,6` give `O,E,O,E,O,E`, so `result` is `"OEOEOE"`. Its length is `6`.

**Q3**
```
{'b': 1, 'a': 3, 'n': 2}
```
We count letters in `"banana"`. Keys appear in the order each letter is first seen: `b`, then `a`, then `n`. Final counts: `b` once, `a` three times, `n` twice.

**Q4**
```
*
**
***
```
The outer loop runs for `i = 1, 2, 3`. The inner loop adds `i` stars to `line`, so each row has one more star than the last.

**Q5**
```
['hello', 'howdy']
2
```
`is_long` returns `True` when a word has 5 or more letters. Only `"hello"` and `"howdy"` qualify, so the list has 2 items.

**Q6**
```
120
0
```
This computes `5! = 5 * 4 * 3 * 2 * 1 = 120`. The loop runs while `n > 0` and decreases `n` each time, so when it ends `n` is `0`.

**Q7**
```
quick
4
```
`split()` makes `['the', 'quick', 'brown', 'fox']`. We keep the longest word seen. `"quick"` (5 letters) beats `"the"`, `"brown"` (also 5) does not replace it because the test is strictly greater. There are `4` words.

**Q8**
```
Passed: ['alice', 'bob']
Failed: ['carol']
```
We loop the dictionary's keys. `alice` (90) and `bob` (75) are `>= 70`, so they pass; `carol` (60) fails.

**Q9**
```
45
3
15
```
Negatives (`-5`, `-3`) are skipped by `continue`. The kept values are `10, 20, 15`: `total = 45`, `count = 3`, and `45 // 3 = 15`.

**Q10**
```
3 x 4
```
We search the table for a product equal to `12`. Scanning `i = 1,2,3...`, the first hit is `3 * 4 = 12`. The inner `break` stops the inner loop, and the outer `break` (because `found` is no longer empty) stops the search.

**Q11**
```
Alice Smith (AS)
Bob Jones (BJ)
```
`.title()` capitalises each word. The initials are built from the first letter of each title-cased word: `Alice Smith` -> `AS`, `Bob Jones` -> `BJ`.

**Q12**
```
apples: low
bananas: out of stock
cherries: ok
```
For each item: `0` -> "out of stock", below `10` -> "low", otherwise "ok". So `apples` (5) is low, `bananas` (0) is out of stock, `cherries` (12) is ok.

---

## 02_find_the_bug.py

One-line fix for each, with the idea behind it.

**running_max** - change `if n < biggest` to `if n > biggest`. To track the largest value you replace `biggest` only when you find something bigger.

**count_words** - change `total += word` to `total += 1`. You want to count words, so add `1` per word; `total += word` tries to add a string to a number.

**average** - change `return total / len(numbers) + 1` to `return total / len(numbers)`. The `+ 1` does not belong; the mean is just sum divided by count.

**first_even** - remove the `else: return -1` inside the loop; keep the `return -1` at the very end. The bug is that returning `-1` on the first odd number quits before checking the rest. Only after the whole list has no evens should you return `-1`.

```python
def first_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            return n
    return -1
```

**build_acronym** - change `word[1]` to `word[0]`. Index `0` is the first letter; index `1` is the second.

**count_in_stock** - change `if quantity >= 0` to `if quantity > 0`. A quantity of `0` is out of stock. With `>=`, a zero-quantity item still gets counted, so `{'a':3,'b':0,'c':5}` wrongly counts as `3` instead of `2`.

**repeat_each** - change `result = char * 2` to `result += char * 2`. Using `=` overwrites `result` each pass, so only the last character survives. `+=` builds the string up.

**grade_letter** - the `80-89` and `70-79` branches are in the wrong order. Check `>= 80` before `>= 70`:

```python
if score >= 90:
    return "A"
elif score >= 80:
    return "B"
elif score >= 70:
    return "C"
else:
    return "F"
```
Order matters in an `if`/`elif` chain: the first matching branch wins, so the stricter cutoff must come first.

---

## 03_fill_in_the_blank.py

| Function | Blank(s) filled |
|----------|-----------------|
| `sum_of_evens` | `if n % 2 == 0:` |
| `count_long_words` | `if len(word) >= minimum:` |
| `make_initials` | `initials += word[0]` and `return initials.upper()` |
| `tally` | `if letter in counts:` and `counts[letter] = 1` |
| `highest_scorer` | `if scores[name] > best_score:` |
| `reverse_words` | `range(len(words) - 1, -1, -1)` and `if i > 0:` |
| `clamp` | `return low` and `elif value > high:` |

Notes worth absorbing:
- `reverse_words` walks the indexes backward. `range(len(words) - 1, -1, -1)` starts at the last index, stops before `-1` (so it includes `0`), and steps by `-1`. The `if i > 0` adds a space after every word except the last.
- `tally` is the same counting pattern as Q3 in the predict file: check `in` first, then either bump the count or start it at `1`.
- `clamp` returns `low` when the value is too small and `high` when it is too big; otherwise the value is already in range.
