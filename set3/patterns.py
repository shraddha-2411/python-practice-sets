"""
SET 3 - PATTERN TOOLBOX  (CS50P Weeks 0-2)

This file is NOT a quiz. It is a cookbook of the small, reusable patterns you
will reach for again and again when solving problems. The goal: when you face a
new problem, you should spend your thinking on the LOGIC ("what steps solve
this?") and not on "how do I even write a loop that counts things?".

Each pattern is a function with:
  - a docstring saying USE WHEN you would reach for it,
  - a comment on the key line(s) that make the pattern work,
  - a demonstration at the bottom so you can run it and SEE the result.

Run it:  python3 set3/patterns.py

Read it once top to bottom. Then keep PATTERNS.md open as a quick reference
while you solve problems. Everything here uses only Week 0-2 tools: variables,
conditionals, loops, lists, dicts, strings, range, slicing, in, len, append.
"""


# ===========================================================================
# A. ACCUMULATOR  -  build up ONE answer while looping
# ===========================================================================

def count_matching(numbers):
    """USE WHEN: you need 'how many items satisfy a condition?'.
    The shape: start a counter at 0, add 1 each time the condition holds."""
    count = 0                      # the accumulator starts empty (0)
    for n in numbers:
        if n > 0:                  # <-- swap this for your own condition
            count += 1
    return count


def average(numbers):
    """USE WHEN: you need the mean of a list.
    The shape: accumulate a total, then divide by how many there were."""
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)    # careful: this breaks if the list is empty


def join_with_commas(words):
    """USE WHEN: you need to glue pieces into one string with separators
    BETWEEN them (not after the last one).
    The shape: add a separator before every piece except the first."""
    result = ""
    for word in words:
        if result != "":           # not the first piece? put a separator first
            result += ", "
        result += word
    return result


# ===========================================================================
# B. SEARCH & CHECK  -  look through items for something
# ===========================================================================

def find_first_even(numbers):
    """USE WHEN: you want the FIRST item matching a condition, or a fallback
    if none match. The shape: return as soon as you find it; return a sentinel
    (here None) after the loop if you never did.
    Tip: test the result with 'is None', not 'if not result' - a found value of
    0 (or "") is falsy and would look like 'not found' to a plain if-check."""
    for n in numbers:
        if n % 2 == 0:
            return n               # found it -> leave immediately
    return None                    # loop finished -> nothing matched


def position_of(items, target):
    """USE WHEN: you need WHERE something is (its index), not just whether it
    exists. The shape: count positions with range(len(...)), return the index."""
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1                      # common convention for 'not found'


def any_negative(numbers):
    """USE WHEN: 'is there AT LEAST ONE item that matches?'.
    The shape: assume False, flip to True on the first match, can stop early."""
    found = False
    for n in numbers:
        if n < 0:
            found = True
            break                  # one is enough; no need to keep looking
    return found


def all_positive(numbers):
    """USE WHEN: 'do ALL items match?'.
    The shape: assume True, flip to False on the first item that FAILS."""
    result = True
    for n in numbers:
        if n <= 0:                 # found a counterexample
            result = False
            break
    return result


# ===========================================================================
# C. BUILD A NEW LIST  -  produce a new list from an old one
# ===========================================================================

def keep_positive(numbers):
    """USE WHEN: you want a NEW list with only the items that match (filter).
    The shape: start an empty list, append the ones you want to keep."""
    result = []
    for n in numbers:
        if n > 0:                  # <-- your keep-condition
            result.append(n)
    return result


def double_each(numbers):
    """USE WHEN: you want a new list where each item is TRANSFORMED (map).
    The shape: start empty, append the transformed version of each item."""
    result = []
    for n in numbers:
        result.append(n * 2)       # <-- your transformation
    return result


def remove_duplicates(items):
    """USE WHEN: you need each value only once, keeping first-seen order.
    The shape: append only if you have NOT already added it."""
    result = []
    for item in items:
        if item not in result:     # 'in' checks membership in the new list
            result.append(item)
    return result


# ===========================================================================
# D. MAX / MIN WITH TRACKING  -  find the best, and WHICH one is best
# ===========================================================================

def largest(numbers):
    """USE WHEN: you need the biggest value (without max()).
    The shape: assume the first is best, replace it whenever you see bigger.
    (Empty list -> numbers[0] crashes. Guard with: if not numbers: return None.)"""
    best = numbers[0]              # seed with a real value, not 0
    for n in numbers:
        if n > best:
            best = n
    return best


def smallest(numbers):
    """USE WHEN: you need the smallest value (without min()).
    The SAME shape as largest - just flip the comparison from > to <.
    That is the whole trick: max and min are one pattern with the sign flipped."""
    best = numbers[0]              # seed with a real value, not 0
    for n in numbers:
        if n < best:               # <-- the only change from largest
            best = n
    return best


def name_of_top_scorer(scores):
    """USE WHEN: you need WHICH item is the best, not just the best value.
    The shape: track BOTH the best value AND the thing it belongs to. Seed from
    the FIRST item you see (just like largest above) - NOT a magic number like
    -1, which would be wrong the moment the real scores are all negative."""
    best_name = None
    best_score = None              # "nothing seen yet" - filled by the 1st item
    for name in scores:            # looping a dict gives its keys
        if best_score is None or scores[name] > best_score:
            best_score = scores[name]
            best_name = name       # remember who, not just the number
    return best_name               # None only if the dict was empty


# ===========================================================================
# E. DICTIONARIES  -  count, group, and look things up
# ===========================================================================

def count_frequencies(items):
    """USE WHEN: 'how many times does each value appear?' (a tally).
    The shape: first time you see a key, start it at 1; after that, add 1.
    This 'have I seen it before?' check is one of THE most useful patterns."""
    counts = {}
    for item in items:
        if item in counts:
            counts[item] += 1      # seen before -> increment
        else:
            counts[item] = 1       # first time -> initialise
    return counts


def total_per_category(categories, amounts):
    """USE WHEN: you need to SUM (or accumulate) an amount per key, not just
    count occurrences. The two lists line up by position: categories[i] spent
    amounts[i].
    The shape: same 'first time, initialise; after that, add' as the tally, but
    you add the AMOUNT instead of always adding 1."""
    totals = {}
    for i in range(len(categories)):
        category = categories[i]
        if category in totals:
            totals[category] += amounts[i]   # seen before -> add this amount
        else:
            totals[category] = amounts[i]    # first time -> start at this amount
    return totals


def group_by_first_letter(words):
    """USE WHEN: you need to bucket items into groups (a dict of lists).
    The shape: if the bucket does not exist yet, create an empty list, then
    append into it."""
    groups = {}
    for word in words:
        key = word[0]              # <-- whatever decides the group
        if key not in groups:
            groups[key] = []       # make the empty bucket the first time
        groups[key].append(word)
    return groups


def describe_day(day):
    """USE WHEN: you want to map an input to an output (a lookup table).
    A dict often replaces a long if/elif chain. The shape: define the map once,
    then index into it (with a fallback for missing keys)."""
    names = {1: "Mon", 2: "Tue", 3: "Wed", 4: "Thu", 5: "Fri"}
    if day in names:
        return names[day]
    return "weekend"               # fallback when the key is not in the map


# ===========================================================================
# F. WALKING SEQUENCES  -  in parallel, or comparing neighbours
# ===========================================================================

def pair_up(lefts, rights):
    """USE WHEN: you have two lists lined up by position and need BOTH at once.
    The shape: loop the index range, use the SAME i to read from each list.
    Here we just stitch each pair into a string - but the point is the SHAPE:
    once you can read lefts[i] and rights[i] together, you can do anything with
    them (add, multiply, compare). Bring your own operation."""
    result = []
    for i in range(len(lefts)):
        # lefts[i] and rights[i] are the same row
        result.append(f"{lefts[i]}={rights[i]}")
    return result


def count_increases(numbers):
    """USE WHEN: you need to compare each item with the one BEFORE it.
    The shape: start at index 1, compare numbers[i] with numbers[i - 1]."""
    count = 0
    for i in range(1, len(numbers)):   # start at 1 so i-1 is valid
        if numbers[i] > numbers[i - 1]:
            count += 1
    return count


def all_pairs(items):
    """USE WHEN: you need every combination of two items (nested loop).
    The shape: outer loop picks the first, inner loop picks the second.
    Starting the inner loop at i+1 avoids repeats and self-pairs."""
    pairs = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            pairs.append(f"{items[i]}-{items[j]}")
    return pairs


# ===========================================================================
# G. STRINGS  -  the same patterns, applied to text
# ===========================================================================

def count_char(text, target):
    """USE WHEN: count how often a character appears (an accumulator over text;
    a string is just a sequence of characters you can loop over)."""
    count = 0
    for char in text:
        if char == target:
            count += 1
    return count


def capitalize_each_word(sentence):
    """USE WHEN: process a sentence word by word, then rebuild it.
    The shape: split into words, transform each, join back together."""
    words = sentence.split()       # "hello there" -> ["hello", "there"]
    result = []
    for word in words:
        result.append(word.capitalize())   # "hello" -> "Hello"
    return " ".join(result)        # ["Hello","There"] -> "Hello There"


def keep_letters(text):
    """USE WHEN: you build a NEW string one character at a time (keep some,
    drop others, or transform each). This is the filter/map shape from Group C,
    but accumulating into a STRING with += instead of into a list with append.
    The shape: start with an empty string, add the characters you want."""
    result = ""
    for char in text:
        if char != " ":            # <-- your keep-condition (here: drop spaces)
            result += char
    return result


# ===========================================================================
# H. NUMBERS & MULTI-WAY CHOICES
# ===========================================================================

def classify(n):
    """USE WHEN: you sort one value into named buckets (an if/elif ladder).
    The shape: order branches from most specific to least; the first true one
    wins, so put tighter cutoffs first."""
    if n == 0:
        return "zero"
    elif n % 2 == 0:
        return "even"
    else:
        return "odd"


def clamp(value, low, high):
    """USE WHEN: you need to keep a number inside a range.
    The shape: floor it at low, cap it at high, otherwise leave it alone."""
    if value < low:
        return low
    elif value > high:
        return high
    return value


# ===========================================================================
# DEMOS  -  run the file to see every pattern in action.
# ===========================================================================
if __name__ == "__main__":
    print("A. ACCUMULATOR")
    print("  count_matching([3, -1, 4, -2, 5]) =", count_matching([3, -1, 4, -2, 5]))
    print("  average([2, 4, 9]) =", average([2, 4, 9]))
    print("  join_with_commas(['red', 'green', 'blue']) =",
          repr(join_with_commas(["red", "green", "blue"])))

    print("\nB. SEARCH & CHECK")
    print("  find_first_even([1, 3, 6, 8]) =", find_first_even([1, 3, 6, 8]))
    print("  find_first_even([1, 3, 5]) =", find_first_even([1, 3, 5]))
    print("  position_of(['a', 'b', 'c'], 'c') =", position_of(["a", "b", "c"], "c"))
    print("  any_negative([2, 4, -1]) =", any_negative([2, 4, -1]))
    print("  all_positive([2, 4, 6]) =", all_positive([2, 4, 6]))

    print("\nC. BUILD A NEW LIST")
    print("  keep_positive([3, -1, 4, -2]) =", keep_positive([3, -1, 4, -2]))
    print("  double_each([1, 2, 3]) =", double_each([1, 2, 3]))
    print("  remove_duplicates([1, 2, 2, 3, 1]) =", remove_duplicates([1, 2, 2, 3, 1]))

    print("\nD. MAX / MIN WITH TRACKING")
    print("  largest([3, 9, 2, 7]) =", largest([3, 9, 2, 7]))
    print("  smallest([3, 9, 2, 7]) =", smallest([3, 9, 2, 7]))
    print("  name_of_top_scorer({'a': 10, 'b': 30, 'c': 20}) =",
          name_of_top_scorer({"a": 10, "b": 30, "c": 20}))
    print("  name_of_top_scorer({'a': -10, 'b': -3}) =",   # works on negatives now
          name_of_top_scorer({"a": -10, "b": -3}))

    print("\nE. DICTIONARIES")
    print("  count_frequencies('banana') =", count_frequencies("banana"))
    print("  total_per_category(['food','toy','food'], [10, 5, 4]) =",
          total_per_category(["food", "toy", "food"], [10, 5, 4]))
    print("  group_by_first_letter(['apple', 'avocado', 'banana']) =",
          group_by_first_letter(["apple", "avocado", "banana"]))
    print("  describe_day(3) =", describe_day(3), " describe_day(6) =", describe_day(6))

    print("\nF. WALKING SEQUENCES")
    print("  pair_up(['a', 'b', 'c'], [1, 2, 3]) =", pair_up(["a", "b", "c"], [1, 2, 3]))
    print("  count_increases([1, 3, 2, 5, 4]) =", count_increases([1, 3, 2, 5, 4]))
    print("  all_pairs(['a', 'b', 'c']) =", all_pairs(["a", "b", "c"]))

    print("\nG. STRINGS")
    print("  count_char('mississippi', 's') =", count_char("mississippi", "s"))
    print("  capitalize_each_word('hello there') =",
          repr(capitalize_each_word("hello there")))
    print("  keep_letters('a b c') =", repr(keep_letters("a b c")))

    print("\nH. NUMBERS & MULTI-WAY CHOICES")
    print("  classify(0), classify(4), classify(7) =",
          classify(0), classify(4), classify(7))
    print("  clamp(15, 0, 10), clamp(-3, 0, 10), clamp(5, 0, 10) =",
          clamp(15, 0, 10), clamp(-3, 0, 10), clamp(5, 0, 10))
