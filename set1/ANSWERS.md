# Set 1 - Answer Key

Look here only after you have genuinely tried each exercise.
The "why" matters more than the "what" - read the explanations even for the ones you got right.

---

## 01_predict_output.py

**Q1** -> `2026-06-28`
`sep="-"` replaces the space that `print` normally puts between arguments.

**Q2** -> `53`
`"5"` and `"3"` are strings, so `+` joins them. It does **not** add to 8. This is the single most common beginner trap: `input()` always hands you a string, so `"5" + "3"` is `"53"`.

**Q3** -> `2.5`, then `2`, then `2`
`/` is true division and always gives a `float` (`2.5`). `//` floors the result to `2`. `%` is the remainder of `10 / 4`, which is `2`.

**Q4** -> `256`
`**` groups right to left, so this is `2 ** (2 ** 3)` = `2 ** 8` = `256`, not `(2 ** 2) ** 3` = `64`.

**Q5** -> `Bob Smith`
`.strip()` removes the outer spaces, then `.title()` capitalises the first letter of each word. Methods run left to right.

**Q6** -> `101010`
`typed` is the string `"10"`. A string times an int repeats it, so `"10" * 3` is `"101010"`. It is not `30`.

**Q7** -> `B` then `graded`
`85` is not `>= 90` but is `>= 80`, so only the `B` branch runs. Once one `elif` matches, the rest are skipped. The final `print("graded")` is not part of the chain, so it always runs.

**Q8** -> `False False True True`
`0` is falsy and `""` (empty string) is falsy. But `"0"` is a non-empty string and `" "` is a non-empty string (one space), so both are truthy. Truthiness is about whether the value is "empty/zero", not about what the characters say.

**Q9** -> `True`, `True`, `False`
- `x > 0 and x < 10` -> `True and True` -> `True`
- `x > 0 or x > 100` -> `True or False` -> `True` (only one side needs to be true)
- `not x == 5` -> `not True` -> `False`

**Q10** -> `True`, `True`, `False`
`in` checks for a substring. `"@"` and `"alice"` are both inside the email. `"ALICE"` is not, because comparison is case-sensitive.

**Q11** -> `10`
`range(1, 5)` produces `1, 2, 3, 4` (the stop value `5` is excluded). `1 + 2 + 3 + 4 = 10`.

**Q12** -> `0 3 6 9 ` (followed by a newline)
`range(0, 10, 3)` steps by 3: `0, 3, 6, 9`. The next would be `12`, which is past the stop of `10`, so it stops. `end=" "` keeps them on one line.

**Q13** -> `1 3 5 `
For `n` in `1..7`: even numbers hit `continue` and are skipped (`2, 4, 6`). When `n == 7` we `break` before printing. So only `1, 3, 5` print.

**Q14** -> `prog`, then `ing`, then `gnimmargorp`
- `word[0:4]` -> indices 0,1,2,3 -> `prog`
- `word[-3:]` -> last three characters -> `ing`
- `word[::-1]` -> reversed -> `gnimmargorp`

**Q15** -> `alice` then `bob`
Looping over a dictionary loops over its **keys**, not its values. To get the ages you would write `ages[x]` or loop over `ages.values()`.

**Q16 (trap)** -> `[1, 2, 3, 1, 2, 3, 1]`
The list starts as `[1, 2, 3]`. As the loop reads each item it appends a copy, so the list grows while we walk it. It reads `1` (append 1 -> len 4), `2` (append 2 -> len 5), `3` (append 3 -> len 6), then the next item `1` (append 1 -> len 7), and now `len >= 7` so it breaks. Lesson: do not modify a list while looping over it.

**Q17 (trap)** -> `Hi Sam` then `None`
`greet` prints but has no `return`, so it returns `None`. Assigning `value = greet("Sam")` stores `None`, and printing it shows `None`. Printing something is not the same as returning it.

**Q18** -> `1,1 2,2 3,3 ` (note the trailing space)
The inner loop runs fully for each outer value, but we only print when `i == j`. That happens once per outer pass: `1,1`, `2,2`, `3,3`. Because `end=" "` applies to every `print` including the last, there is a trailing space after `3,3`.

---

## 02_find_the_bug.py

Here is the one-line fix for each, with the idea behind it.

**double** - change `n * n` to `n * 2`. `n * n` squares the number; doubling is multiply by 2.

**is_even** - change `n % 2 == 1` to `n % 2 == 0`. A number is even when the remainder after dividing by 2 is `0`. `== 1` tests for odd.

**celsius_to_fahrenheit** - change `c * 9 / 5` to `c * 9 / 5 + 32`. The `+ 32` was missing.

**to_int** - change `text + 1` to `int(text) + 1`. `text` is a string; you cannot add an int to a string. Convert it to an int first.

**count_vowels** - change the condition to `if letter in "aeiou":`. The original `letter == "a" or "e" or "i" ...` is always true, because a non-empty string like `"e"` is truthy on its own. `letter in "aeiou"` is the clean fix. (Writing it out as `letter == "a" or letter == "e" or ...` also works.)

**grade** - change `if score > 60` to `if score >= 60`. The spec says 60 should pass, but `>` excludes 60.

**last_item** - change `items[len(items)]` to `items[len(items) - 1]` (or simply `items[-1]`). Indexes are 0-based, so the last valid index is `len - 1`; `items[len(items)]` is out of range.

**sum_to** - change `range(n)` to `range(1, n + 1)`. `range(n)` gives `0..n-1`, which both starts at 0 and stops one short of `n`.

---

## 03_fill_in_the_blank.py

| Function | Blank(s) filled |
|----------|-----------------|
| `shout` | `return text.upper()` |
| `first_three` | `return word[0:3]` |
| `add_numbers` | `return int(a) + int(b)` |
| `sign` | `elif n < 0:` |
| `count_up_to` | `for i in range(1, n + 1):` |
| `total` | `running += value` |
| `has_at_sign` | `return "@" in email` |
| `longest_word` | `if len(word) > len(best):` |

Notes worth absorbing:
- `add_numbers` is the same string-vs-int idea as Q2: convert with `int()` before adding, or you get `'2022'`.
- `count_up_to` needs `n + 1` because `range` stops before its second argument.
- `running += value` is shorthand for `running = running + value`.
- In `longest_word`, you compare each word against `best` (the best so far), not against itself.
