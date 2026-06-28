# Set 3 - Pattern Cheat Sheet (CS50P Weeks 0-2)

Keep this open while you solve problems.
The idea: most beginner problems are a **known pattern + your specific condition**.
Once you recognise the pattern, the implementation is automatic and you can spend your brain on the logic.

`patterns.py` has a runnable, fully-commented version of every pattern below. Run it once: `python3 set3/patterns.py`.

---

## How to use this

When you get a problem, ask: **"what shape is this?"**

| If the problem says... | Reach for... |
|------------------------|--------------|
| "how many ...?" | Accumulator (count) |
| "what is the total / average?" | Accumulator (sum) |
| "the first one that ...?" | Search, return early |
| "is there any ...?" / "do all ...?" | Flag (any / all) |
| "a list of only the ones that ...?" | Build-a-new-list (filter) |
| "a list where each is changed ...?" | Build-a-new-list (transform) |
| "the biggest / smallest / best ...?" | Max-min with tracking |
| "how many times does each ... appear?" | Dict counting |
| "total / sum an amount per category?" | Dict sum-per-key |
| "group these by ...?" | Dict of lists |
| "build a new string from these characters?" | String accumulate (`result += ...`) |
| "for each row of two lined-up lists ...?" | Walk by index |
| "compare each to the previous ...?" | Walk from index 1 |
| "keep asking until the input is valid" | Input loop |

---

## A. Accumulator - build one answer while looping

**Count how many match:**
```python
count = 0
for n in numbers:
    if CONDITION:
        count += 1
```

**Sum / average:**
```python
total = 0
for n in numbers:
    total += n
average = total / len(numbers)   # guard against an empty list
```

**Join pieces with a separator BETWEEN them:**
```python
result = ""
for word in words:
    if result != "":      # not the first -> add separator first
        result += ", "
    result += word
```
Shortcut if you do not need custom logic: `", ".join(words)`.

---

## B. Search and check

**First match, with a fallback if none:**
```python
for n in numbers:
    if CONDITION:
        return n          # found -> leave now
return None               # never found
```

**Where is it (the index)?**
```python
for i in range(len(items)):
    if items[i] == target:
        return i
return -1
```

**Is there at least one? (any)**
```python
found = False
for n in numbers:
    if CONDITION:
        found = True
        break             # one is enough
```

**Do all of them match? (all)**
```python
result = True
for n in numbers:
    if not CONDITION:     # found a counterexample
        result = False
        break
```

---

## C. Build a new list

**Filter (keep some):**
```python
result = []
for n in numbers:
    if CONDITION:
        result.append(n)
```

**Transform (change each):**
```python
result = []
for n in numbers:
    result.append(n * 2)   # your transformation
```

**Remove duplicates (keep first-seen order):**
```python
result = []
for item in items:
    if item not in result:
        result.append(item)
```

---

## D. Max / min, and which item owns it

**Biggest value:**
```python
best = numbers[0]          # seed with a real value, not 0
for n in numbers:
    if n > best:
        best = n
```

**Smallest value** - same shape, just flip `>` to `<`:
```python
best = numbers[0]
for n in numbers:
    if n < best:           # the only change
        best = n
```

**Which item is best (track the owner too):**
```python
best_name = None
best_score = None          # "nothing seen yet" - seed from the first item,
for name in scores:        # NOT a magic number like -1 (wrong on all-negatives)
    if best_score is None or scores[name] > best_score:
        best_score = scores[name]
        best_name = name
```

---

## E. Dictionaries

**Count frequencies (a tally) - the most useful dict pattern:**
```python
counts = {}
for item in items:
    if item in counts:
        counts[item] += 1
    else:
        counts[item] = 1
```

**Sum an amount per key (a tally, but add the amount instead of 1):**
```python
totals = {}
for i in range(len(categories)):
    key = categories[i]
    if key in totals:
        totals[key] += amounts[i]
    else:
        totals[key] = amounts[i]
```

**Group into buckets (dict of lists):**
```python
groups = {}
for word in words:
    key = word[0]
    if key not in groups:
        groups[key] = []   # create the empty bucket first
    groups[key].append(word)
```

**Lookup table (a dict instead of a long if/elif):**
```python
names = {1: "Mon", 2: "Tue", 3: "Wed"}
if day in names:
    return names[day]
return "unknown"           # fallback for a missing key
```

---

## F. Walking sequences

**Two lists lined up by position** (read both at the same `i`, then do whatever the problem needs with the pair):
```python
for i in range(len(lefts)):
    # lefts[i] and rights[i] are the same row
    ...                        # add them, multiply them, compare them - your call
```

**Compare each item to the one before it:**
```python
for i in range(1, len(numbers)):   # start at 1 so i-1 is valid
    if numbers[i] > numbers[i - 1]:
        count += 1
```

**Every pair (no repeats, no self-pairs):**
```python
for i in range(len(items)):
    for j in range(i + 1, len(items)):
        ...                # items[i] with items[j]
```

---

## G. Strings (same patterns, applied to text)

A string is a sequence of characters - you can loop it, index it, slice it.

**Count a character:**
```python
count = 0
for char in text:
    if char == target:
        count += 1
```

**Build a NEW string one character at a time (keep/drop/transform):**
```python
result = ""
for char in text:
    if char != " ":            # your keep-condition
        result += char
```
This is the filter/map shape from Group C, but accumulating into a string with `+=` instead of a list with `append`. The same `+=` move works whenever you build up text piece by piece.

**Process word by word, then rebuild:**
```python
words = sentence.split()       # "a b c" -> ["a", "b", "c"]
# transform each word ...
" ".join(words)                # ["a","b","c"] -> "a b c"
```

**Reverse:** `text[::-1]` (the slice shortcut - just use this; no loop needed).

**Handy string moves you already have:**
`.lower()` / `.upper()`, `.strip()` (trim spaces), `.replace(a, b)`, `text[a:b]` (slice), `letter in word` (contains).

---

## H. Numbers and multi-way choices

**If/elif ladder - first true branch wins, so order matters:**
```python
if n == 0:
    return "zero"
elif n % 2 == 0:
    return "even"
else:
    return "odd"
```
Put the most specific / tightest condition first. (If you check `n % 2 == 0` before `n == 0`, then `0` would be caught as "even".)

**Keep a number inside a range (clamp):**
```python
if value < low:
    return low
elif value > high:
    return high
return value
```

**Useful arithmetic you have:** `a // b` (whole part), `a % b` (remainder - the even/odd and "every Nth" workhorse), `a ** b` (power), `round(x, 2)`.

---

## I. Talking to the user (interactive - cannot auto-run in the quiz files)

**Read a number (input always gives a string, so convert):**
```python
age = int(input("Age: "))      # int("25") -> 25
price = float(input("Price: "))
```

**Keep asking until the input is valid:**
```python
while True:
    answer = input("Pick yes or no: ").lower().strip()
    if answer == "yes" or answer == "no":
        break                  # good input -> leave the loop
    print("Please type yes or no.")
```

**Sum numbers until the user is done:**
```python
total = 0
while True:
    line = input("Number (or 'done'): ")
    if line == "done":
        break
    total += int(line)
```

---

### The one habit that ties it together

Before writing any code, say the steps out loud in plain words:
*"Start a counter at zero. Look at each price. If it's negative, skip it. Otherwise add it up and count it. At the end, divide."*
Each sentence usually maps to one pattern above. Translate sentence by sentence - that is the whole job.
