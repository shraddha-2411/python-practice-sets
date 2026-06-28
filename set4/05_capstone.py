"""
SET 4, RUNG 5 - CAPSTONE: BUILD FROM A BLANK PAGE  (CS50P Weeks 0-2)

This is the whole point of Set 4. No stubs, no named steps, no pattern hints,
no plan template. Just a goal, some examples, and an empty function. You decide
everything: what the steps are, what to loop over, what to accumulate, how the
pieces fit. This is exactly the blank page you have been building up to.

You are NOT without a safety net: each function has checks at the bottom, so you
still get PASS/FAIL feedback - you are just not given any structure to fill in.

How to attack a blank page (your own method now, but if you freeze, recall it):
  1. Say the goal out loud in plain English.
  2. Break it into steps - "say the steps out loud" (Set 3 cheat sheet).
  3. Name the pattern each step is (accumulate? filter? tally? max?).
  4. Write one step, run, see it move. Build up, do not write it all at once.
  5. You may write SMALL helper functions of your own if it makes a task simpler.

Run it:  python3 set4/05_capstone.py   -> aim for all PASS.

Take your time. Finishing even one of these from a truly blank start is a bigger
milestone than all of Set 1. There is no shame in checking the Set 3 cheat sheet;
there is no shortcut in reading the answer key before you have genuinely tried.
"""


def word_frequencies(text):
    """Goal: count how many times each word appears in a sentence.
    Words are separated by spaces. Return a dict of word -> count.

    word_frequencies("the cat the dog the bird") -> {"the": 3, "cat": 1, "dog": 1, "bird": 1}
    word_frequencies("hi") -> {"hi": 1}
    word_frequencies("") -> {}
    """
    return None


def running_totals(numbers):
    """Goal: return a new list where each element is the sum of all numbers up to
    and including that position (a "running total").

    running_totals([1, 2, 3, 4]) -> [1, 3, 6, 10]
    running_totals([5]) -> [5]
    running_totals([]) -> []
    """
    return None


def filter_and_double(numbers):
    """Goal: return a new list containing only the EVEN numbers, each DOUBLED.

    filter_and_double([1, 2, 3, 4]) -> [4, 8]
    filter_and_double([1, 3, 5]) -> []
    """
    return None


def longest_streak(values):
    """Goal: given a list, return the length of the longest run of the SAME value
    repeated in a row.

    longest_streak([1, 1, 2, 2, 2, 3]) -> 3   (the three 2s)
    longest_streak([4, 4, 4, 4]) -> 4
    longest_streak([1, 2, 3]) -> 1
    longest_streak([]) -> 0
    """
    return None


def summarize(numbers):
    """Goal: return a dict summarizing a non-empty list of numbers with the keys
    "count", "total", "min", and "max". Do this WITHOUT using the built-in
    min()/max()/sum() - build them yourself with loops.

    summarize([3, 1, 4, 1, 5]) -> {"count": 5, "total": 14, "min": 1, "max": 5}
    summarize([7]) -> {"count": 1, "total": 7, "min": 7, "max": 7}
    """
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
    check("word_frequencies('the cat the dog the bird')",
          lambda: word_frequencies("the cat the dog the bird"),
          {"the": 3, "cat": 1, "dog": 1, "bird": 1})
    check("word_frequencies('')", lambda: word_frequencies(""), {})
    check("running_totals([1, 2, 3, 4])",
          lambda: running_totals([1, 2, 3, 4]), [1, 3, 6, 10])
    check("running_totals([])", lambda: running_totals([]), [])
    check("filter_and_double([1, 2, 3, 4])",
          lambda: filter_and_double([1, 2, 3, 4]), [4, 8])
    check("filter_and_double([1, 3, 5])",
          lambda: filter_and_double([1, 3, 5]), [])
    check("filter_and_double([0, -2, 5])  (0 and negatives are even too)",
          lambda: filter_and_double([0, -2, 5]), [0, -4])
    check("longest_streak([1, 1, 2, 2, 2, 3])",
          lambda: longest_streak([1, 1, 2, 2, 2, 3]), 3)
    check("longest_streak([4, 4, 4, 4])",
          lambda: longest_streak([4, 4, 4, 4]), 4)
    check("longest_streak([5, 5, 5, 1, 2])  (longest run is at the start)",
          lambda: longest_streak([5, 5, 5, 1, 2]), 3)
    check("longest_streak([1, 2, 3])", lambda: longest_streak([1, 2, 3]), 1)
    check("longest_streak([])", lambda: longest_streak([]), 0)
    check("summarize([3, 1, 4, 1, 5])",
          lambda: summarize([3, 1, 4, 1, 5]),
          {"count": 5, "total": 14, "min": 1, "max": 5})
    check("summarize([7])", lambda: summarize([7]),
          {"count": 1, "total": 7, "min": 7, "max": 7})
    check("summarize([-3, -1, -5])  (all negative: min/max must NOT seed at 0)",
          lambda: summarize([-3, -1, -5]),
          {"count": 3, "total": -9, "min": -5, "max": -1})
