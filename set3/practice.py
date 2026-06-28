"""
SET 3 - APPLY THE PATTERNS  (CS50P Weeks 0-2)

Now you USE the toolbox. Each function below is empty (it just `return None`)
with a docstring describing what it should do, plus examples. There are NO
pattern hints on purpose: the most important skill is looking at a problem and
deciding for YOURSELF which shape it is. That decision is the real work.

For each one, ask yourself: "What shape is this?"
  - Am I counting something, or adding it up?      (accumulator)
  - Looking for the first thing that matches?       (search, return early)
  - Building a new list or string from an old one?  (filter / transform)
  - Finding the biggest / smallest / best?          (max-min with tracking)
  - Tallying or grouping by key?                     (dictionary)
  - Walking two lists together, or comparing neighbours? (walk by index)

Steps:
  1. Read the docstring. Say the steps out loud in plain words.
  2. Decide which shape fits. Only if you are stuck, open PATTERNS.md and scan
     the "what shape is this?" table - but try to name it yourself first.
  3. Write the function body.
  4. Run the file:  python3 set3/practice.py   -> aim for all PASS.

Try each one before peeking at ANSWERS.md.
"""


def count_evens(numbers):
    """Return how many numbers in the list are even.
    count_evens([1, 2, 3, 4, 6]) -> 3"""
    return None


def sum_of_positives(numbers):
    """Return the total of only the positive numbers (ignore negatives and 0).
    sum_of_positives([5, -3, 10, -1, 2]) -> 17"""
    return None


def first_word_longer_than(words, n):
    """Return the first word with MORE than n letters, or None if there is none.
    first_word_longer_than(['hi', 'cat', 'tiger', 'ox'], 3) -> 'tiger'"""
    return None


def has_duplicate(items):
    """Return True if any value appears more than once, else False.
    has_duplicate([1, 2, 3, 2]) -> True ;  has_duplicate([1, 2, 3]) -> False"""
    return None


def names_starting_with(names, letter):
    """Return a NEW list of names that start with the given letter.
    names_starting_with(['ann', 'bob', 'amy'], 'a') -> ['ann', 'amy']"""
    return None


def lengths_of(words):
    """Return a new list with the length of each word.
    lengths_of(['a', 'bb', 'ccc']) -> [1, 2, 3]"""
    return None


def shortest(words):
    """Return the shortest word in a non-empty list (first one wins on a tie).
    shortest(['apple', 'hi', 'cat']) -> 'hi'"""
    return None


def most_common(items):
    """Return the value that appears most often.
    most_common(['a', 'b', 'a', 'c', 'a', 'b']) -> 'a'
    (This one likely needs TWO shapes working together - think about what you
    need to know before you can answer "which appears most".)"""
    return None


def word_count(sentence):
    """Return a dict mapping each word to how many times it appears.
    word_count('a b a c a') -> {'a': 3, 'b': 1, 'c': 1}"""
    return None


def total_revenue(quantities, prices):
    """quantities[i] and prices[i] describe the same item. Return the total
    revenue: each quantity times its price, all summed.
    total_revenue([2, 1, 3], [5, 10, 2]) -> 26   (2*5 + 1*10 + 3*2)"""
    return None


def count_drops(numbers):
    """Return how many times a number is SMALLER than the one right before it.
    count_drops([3, 5, 2, 2, 8, 1]) -> 2   (5->2 and 8->1)"""
    return None


def initials(full_name):
    """Return the uppercase initials of a name.
    initials('grace murray hopper') -> 'GMH'"""
    return None


# ---------------------------------------------------------------------------
# Checks. Do not edit below this line.
# ---------------------------------------------------------------------------
def check(label, func, expected):
    try:
        got = func()
        status = "PASS" if got == expected else "FAIL"
        print(f"[{status}] {label}: got {got!r}, expected {expected!r}")
    except Exception as error:
        print(f"[FAIL] {label}: raised {type(error).__name__}: {error}")


if __name__ == "__main__":
    check("count_evens([1,2,3,4,6])", lambda: count_evens([1, 2, 3, 4, 6]), 3)
    check("sum_of_positives([5,-3,10,-1,2])",
          lambda: sum_of_positives([5, -3, 10, -1, 2]), 17)
    check("first_word_longer_than([...], 3)",
          lambda: first_word_longer_than(["hi", "cat", "tiger", "ox"], 3), "tiger")
    check("first_word_longer_than(['hi','ox'], 3)",
          lambda: first_word_longer_than(["hi", "ox"], 3), None)
    check("has_duplicate([1,2,3,2])", lambda: has_duplicate([1, 2, 3, 2]), True)
    check("has_duplicate([1,2,3])", lambda: has_duplicate([1, 2, 3]), False)
    check("names_starting_with(['ann','bob','amy'], 'a')",
          lambda: names_starting_with(["ann", "bob", "amy"], "a"), ["ann", "amy"])
    check("lengths_of(['a','bb','ccc'])",
          lambda: lengths_of(["a", "bb", "ccc"]), [1, 2, 3])
    check("shortest(['apple','hi','cat'])",
          lambda: shortest(["apple", "hi", "cat"]), "hi")
    check("most_common(['a','b','a','c','a','b'])",
          lambda: most_common(["a", "b", "a", "c", "a", "b"]), "a")
    check("word_count('a b a c a')",
          lambda: word_count("a b a c a"), {"a": 3, "b": 1, "c": 1})
    check("total_revenue([2,1,3], [5,10,2])",
          lambda: total_revenue([2, 1, 3], [5, 10, 2]), 26)
    check("count_drops([3,5,2,2,8,1])",
          lambda: count_drops([3, 5, 2, 2, 8, 1]), 2)
    check("initials('grace murray hopper')",
          lambda: initials("grace murray hopper"), "GMH")
