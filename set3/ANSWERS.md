# Set 3 - Practice Answer Key

These are reference solutions for `practice.py`. There is more than one correct way to write each - if yours passes the checks and uses a pattern from the toolbox, it is right.
The point is to notice which pattern each problem maps to.

---

**count_evens** - Accumulator (count). Condition: `n % 2 == 0`.
```python
def count_evens(numbers):
    count = 0
    for n in numbers:
        if n % 2 == 0:
            count += 1
    return count
```

**sum_of_positives** - Accumulator (sum) with a condition.
```python
def sum_of_positives(numbers):
    total = 0
    for n in numbers:
        if n > 0:
            total += n
    return total
```

**first_word_longer_than** - Search, return early; `None` if nothing matches.
```python
def first_word_longer_than(words, n):
    for word in words:
        if len(word) > n:
            return word
    return None
```

**has_duplicate** - Track what you have seen; if you see it again, it is a duplicate.
```python
def has_duplicate(items):
    seen = []
    for item in items:
        if item in seen:
            return True
        seen.append(item)
    return False
```

**names_starting_with** - Filter into a new list. A name starts with `letter` if `name[0] == letter`.
```python
def names_starting_with(names, letter):
    result = []
    for name in names:
        if name[0] == letter:
            result.append(name)
    return result
```

**lengths_of** - Transform each item into a new list.
```python
def lengths_of(words):
    result = []
    for word in words:
        result.append(len(word))
    return result
```

**shortest** - Min with tracking. Seed with the first word, replace when shorter. Using `<` (strict) keeps the first on a tie.
```python
def shortest(words):
    best = words[0]
    for word in words:
        if len(word) < len(best):
            best = word
    return best
```

**most_common** - Two patterns chained: build a frequency dict (E), then find the key with the largest value (D over the dict).
```python
def most_common(items):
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

**word_count** - `split()` then the tally pattern.
```python
def word_count(sentence):
    counts = {}
    for word in sentence.split():
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts
```

**total_revenue** - Walk by index so you can read both lined-up lists at the same row.
```python
def total_revenue(quantities, prices):
    total = 0
    for i in range(len(quantities)):
        total += quantities[i] * prices[i]
    return total
```

**count_drops** - Compare each item to the previous one; start at index 1 so `i - 1` is valid.
```python
def count_drops(numbers):
    count = 0
    for i in range(1, len(numbers)):
        if numbers[i] < numbers[i - 1]:
            count += 1
    return count
```

**initials** - `split()`, take `word[0]` of each, accumulate into a string, uppercase at the end.
```python
def initials(full_name):
    result = ""
    for word in full_name.split():
        result += word[0]
    return result.upper()
```

---

### What to take away

Look back at the twelve and notice how few distinct shapes there really are: counting, summing, searching, filtering, transforming, tracking a best, and tallying with a dict. Almost every Week 0-2 problem is one of these (or two of them chained). Once you can name the shape, the code writes itself, and your effort goes where it should: figuring out the right condition and the right steps.
