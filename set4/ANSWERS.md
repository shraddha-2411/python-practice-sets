# Set 4 - Answer Key

Look here only after you have genuinely tried - and for the later rungs, only after you have written a plan and attempted code.
There is more than one correct solution; if yours passes the checks and uses a sensible pattern, it is right.

The whole design of Set 4 is a ladder: each rung hands you less, so by the capstone you are building from a blank page.
Notice how the SAME handful of patterns from Set 3 carry you the entire way.

---

## Rung 1 - `01_reorder_loops.py` (Parsons / reorder)

The lesson: every loop has the same skeleton - set up before, work inside, return after.

```python
def p1_total(numbers):
    total = 0
    for n in numbers:
        total += n
    return total

def p2_count_evens(numbers):
    count = 0
    for n in numbers:
        if n % 2 == 0:
            count += 1
    return count

def p3_largest(numbers):
    best = numbers[0]
    for n in numbers:
        if n > best:
            best = n
    return best

def p4_long_words(words):
    result = []
    for word in words:
        if len(word) >= 5:
            result.append(word)
    return result

def p5_count_increases(numbers):
    count = 0
    for i in range(1, len(numbers)):
        if numbers[i] > numbers[i - 1]:
            count += 1
    return count
```
Indentation is the whole game here: `total = 0` is *before* the loop, `total += n` is *inside* it, `return total` is *after* it. Get those three positions right and the loop works.

---

## Rung 2 - `02_modify_program.py` (modify a working program)

Only the changed line(s) shown.

- **greet_all**: `result.append("Hello, " + name + "!")` - add the `+ "!"`.
- **sum_list**: wrap the add in a condition:
  ```python
  for n in numbers:
      if n > 10:
          total += n
  ```
- **first_letters**: `result += word[-1]` - `[-1]` is the last character.
- **label_scores**: add the highest band first, so check `>= 90` before `>= 60`:
  ```python
  if score >= 90:
      result.append("distinction")
  elif score >= 60:
      result.append("pass")
  else:
      result.append("fail")
  ```
- **count_per_word**: change it from counting to a dict of lengths:
  ```python
  result = {}
  for word in words:
      result[word] = len(word)
  return result
  ```

---

## Rung 3 - `03_build_with_stubs.py` (whole program from stubs)

```python
def average(scores):
    total = 0
    for s in scores:
        total += s
    return total / len(scores)

def best_student(students):
    best_name = None
    best_avg = -1
    for student in students:
        avg = average(student["scores"])
        if avg > best_avg:
            best_avg = avg
            best_name = student["name"]
    return best_name

def students_above(students, cutoff):
    result = []
    for student in students:
        if average(student["scores"]) >= cutoff:
            result.append(student["name"])
    return result

def format_line(name, avg):
    return f"{name}: {avg}"
```
The big idea: `best_student` and `students_above` both *call* `average`. Small functions become building blocks for bigger ones. That is how every real program is built. When all four pass, `main()` (already written) prints the full report from these pieces.

---

## Rung 4 - `04_plan_then_build.py` (plan it yourself)

A sample plan is shown for the first one so you can see what "a plan" looks like; then the code.

**total_price** - plan: *accumulate a total; loop the items; for each, add price times qty; return the total.*
```python
def total_price(items):
    total = 0
    for item in items:
        total += item["price"] * item["qty"]
    return total
```

**initials_of** - plan: *build a new list; for each name, build its initials by taking the first letter of each word, uppercase it, append.* (A loop inside a loop - the outer over names, the inner over the words of one name.)
```python
def initials_of(full_names):
    result = []
    for name in full_names:
        letters = ""
        for word in name.split():
            letters += word[0]
        result.append(letters.upper())
    return result
```

**count_by_grade** - plan: *turn each score into a band letter (if/elif), then tally the letters in a dict.*
```python
def count_by_grade(scores):
    counts = {}
    for score in scores:
        if score >= 90:
            band = "A"
        elif score >= 80:
            band = "B"
        elif score >= 70:
            band = "C"
        else:
            band = "F"
        if band in counts:
            counts[band] += 1
        else:
            counts[band] = 1
    return counts
```

**most_frequent** - plan: *step 1, build a frequency dict; step 2, find the key with the biggest count.*
```python
def most_frequent(items):
    counts = {}
    for item in items:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1
    best_key = None
    best_count = -1
    for key in counts:
        if counts[key] > best_count:
            best_count = counts[key]
            best_key = key
    return best_key
```
The tie rule (first to appear wins) falls out for free: a dict remembers keys in the order they were first inserted, and using a strict `>` (not `>=`) means a later item never displaces an earlier one with the same count. So scanning the dict keeps the earliest-seen item among any tie.

---

## Rung 5 - `05_capstone.py` (blank page)

```python
def word_frequencies(text):
    counts = {}
    for word in text.split():
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts

def running_totals(numbers):
    result = []
    total = 0
    for n in numbers:
        total += n
        result.append(total)
    return result

def filter_and_double(numbers):
    result = []
    for n in numbers:
        if n % 2 == 0:
            result.append(n * 2)
    return result

def longest_streak(values):
    if len(values) == 0:
        return 0
    longest = 1
    current = 1
    for i in range(1, len(values)):
        if values[i] == values[i - 1]:
            current += 1
        else:
            current = 1       # streak broken, restart the count at 1
        if current > longest:
            longest = current
    return longest

def summarize(numbers):
    count = 0
    total = 0
    smallest = numbers[0]     # seed min/max with a real value, not 0
    largest = numbers[0]
    for n in numbers:
        count += 1
        total += n
        if n < smallest:
            smallest = n
        if n > largest:
            largest = n
    return {"count": count, "total": total, "min": smallest, "max": largest}
```

Notes on the two hardest ones:
- **longest_streak** keeps TWO counters: `current` (the streak you are in right now) and `longest` (the best you have seen). When the value repeats, `current` grows; when it changes, `current` resets to 1. The empty-list case is handled first because seeding with `values[0]` would crash on an empty list.
- **summarize** seeds `min`/`max` with the first element, not 0 - if you seed `largest = 0` and all numbers are negative, you would wrongly return 0. The accumulator patterns for count, total, min, and max all run inside the same single loop.

---

### The takeaway

You climbed from "reorder the lines someone gave you" to "write the whole thing from one sentence." The patterns never changed - accumulate, filter, tally, track-the-best, walk-by-index. Building a big program is just choosing which of these small shapes each step needs and snapping them together. That is the skill that scales to real, complex programs.
