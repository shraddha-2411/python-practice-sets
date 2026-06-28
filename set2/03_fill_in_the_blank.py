"""
SET 2 - FILL IN THE BLANK  (CS50P Weeks 0-2)

Same difficulty as Set 1, but each function is LONGER. Most of the code is
already written and correct - you only fill the ____ blanks so the function
returns what its docstring describes.

Your job:
  1. Replace each ____ with the right code.
  2. Run the file:  python3 set2/03_fill_in_the_blank.py
  3. Every check should print PASS.

NOTE: This file will NOT run until you replace the ____ blanks, because ____
is not valid Python. That is expected. Fill them in first.

Do NOT edit the check() function or the __main__ block at the bottom.
"""


def sum_of_evens(numbers):
    """Return the sum of only the even numbers in the list.
    sum_of_evens([1, 2, 3, 4, 5, 6]) -> 12."""
    total = 0
    for n in numbers:
        if n % 2 == ____:          # keep only the even ones
            total += n
    return total


def count_long_words(words, minimum):
    """Return how many words have length >= minimum.
    count_long_words(['hi', 'hello', 'hey', 'howdy'], 5) -> 2."""
    count = 0
    for word in words:
        if len(word) ____ minimum:
            count += 1
    return count


def make_initials(full_name):
    """Return the uppercase initials of a name.
    make_initials('ada lovelace') -> 'AL'."""
    initials = ""
    for word in full_name.split():
        initials += word[____]     # the first letter of each word
    return initials.____()         # make it uppercase


def tally(letters):
    """Return a dict mapping each character to how many times it appears.
    tally('aabbc') -> {'a': 2, 'b': 2, 'c': 1}."""
    counts = {}
    for letter in letters:
        if letter ____ counts:     # have we seen this letter before?
            counts[letter] += 1
        else:
            counts[letter] = ____  # first time we see it
    return counts


def highest_scorer(scores):
    """Given a dict of name -> score, return the name with the highest score.
    highest_scorer({'a': 10, 'b': 30, 'c': 20}) -> 'b'."""
    best_name = ""
    best_score = -1
    for name in scores:
        if scores[name] > ____:    # compare against the best score so far
            best_score = scores[name]
            best_name = name
    return best_name


def reverse_words(sentence):
    """Return the sentence with its words in reverse order.
    reverse_words('one two three') -> 'three two one'."""
    words = sentence.split()
    output = ""
    # Walk the words from the LAST index down to the first.
    for i in range(len(words) - 1, -1, ____):   # what step goes backwards?
        output += words[i]
        if i ____ 0:               # add a space after every word except the last
            output += " "
    return output


def clamp(value, low, high):
    """Return value, but no lower than low and no higher than high.
    clamp(15, 0, 10) -> 10.  clamp(-3, 0, 10) -> 0.  clamp(5, 0, 10) -> 5."""
    if value < low:
        return ____
    elif value ____ high:
        return high
    else:
        return value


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
    check("sum_of_evens([1,2,3,4,5,6])",
          lambda: sum_of_evens([1, 2, 3, 4, 5, 6]), 12)
    check("count_long_words([...], 5)",
          lambda: count_long_words(["hi", "hello", "hey", "howdy"], 5), 2)
    check("make_initials('ada lovelace')",
          lambda: make_initials("ada lovelace"), "AL")
    check("tally('aabbc')", lambda: tally("aabbc"),
          {"a": 2, "b": 2, "c": 1})
    check("highest_scorer({'a':10,'b':30,'c':20})",
          lambda: highest_scorer({"a": 10, "b": 30, "c": 20}), "b")
    check("reverse_words('one two three')",
          lambda: reverse_words("one two three"), "three two one")
    check("clamp(15, 0, 10)", lambda: clamp(15, 0, 10), 10)
    check("clamp(-3, 0, 10)", lambda: clamp(-3, 0, 10), 0)
    check("clamp(5, 0, 10)", lambda: clamp(5, 0, 10), 5)
