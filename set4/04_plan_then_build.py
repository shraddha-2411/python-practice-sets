"""
SET 4, RUNG 4 - PLAN IT YOURSELF, THEN BUILD  (CS50P Weeks 0-2)

The scaffolding is coming off. Up to now the steps were named FOR you. Here, you
name them yourself before you write any code. This is the real skill: turning a
plain-English goal into a list of steps.

For EACH function below you will see:
  - a docstring describing the goal and giving examples,
  - a PLAN block (commented out) for you to fill in your own words FIRST,
  - an empty body for you to write after planning.

THE RULE: write the plan before the code. Seriously. Describe the steps in plain
English (which pattern from Set 3? what do you loop over? what do you accumulate?
what do you return?). Each plan sentence usually becomes one or two lines of code.

Workflow:
  1. Fill the PLAN comment for one function.
  2. Translate your plan into code.
  3. Run it:  python3 set4/04_plan_then_build.py  - one check per function.

There are no pattern hints this time. If you get stuck, look at the Set 3 cheat
sheet (PATTERNS.md) and ask "what shape is this problem?". Do not look at the
answer key until you have written a plan and attempted the code.

CHECKPOINT: each function is independent. Stop after any green one if tired.
"""


def total_price(items):
    """Each item is a dict {"name": ..., "price": ..., "qty": ...}.
    Return the total cost: for every item, price * qty, all added up.
    total_price([{"name": "pen", "price": 2, "qty": 3},
                 {"name": "book", "price": 10, "qty": 1}]) -> 16
    """
    # PLAN (fill this in your own words before coding):
    #   - I will accumulate a ...
    #   - I will loop over ...
    #   - For each item I will ...
    #   - At the end I will return ...
    return None


def initials_of(full_names):
    """Given a list of full names, return a list of their initials (uppercase).
    initials_of(["ada lovelace", "alan turing"]) -> ["AL", "AT"]
    """
    # PLAN (your own words):
    #
    #
    return None


def count_by_grade(scores):
    """Return a dict counting how many scores fall in each band:
    "A" for >= 90, "B" for >= 80, "C" for >= 70, "F" otherwise.
    Only include bands that actually occur is NOT required - include a band only
    when you see a score for it (start empty and add as you go).
    count_by_grade([95, 92, 85, 60]) -> {"A": 2, "B": 1, "F": 1}
    """
    # PLAN (your own words). Hint to consider: how do you turn one score into its
    # band letter? Then it becomes the same tally pattern you know.
    #
    #
    return None


def most_frequent(items):
    """Return the item that appears most often. If there is a tie, return the
    tied item that FIRST APPEARS in the list (its earliest occurrence wins).
    most_frequent(["a", "b", "a", "c", "a", "b"]) -> "a"
    most_frequent(["a", "b", "b", "a"]) -> "a"  (tie 2-2; "a" appears first)
    This one is TWO patterns chained. Plan both halves.
    """
    # PLAN (your own words - this is two steps):
    #   Step 1: ...
    #   Step 2: ...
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
    check("total_price(...)",
          lambda: total_price([{"name": "pen", "price": 2, "qty": 3},
                               {"name": "book", "price": 10, "qty": 1}]), 16)
    check("initials_of(['ada lovelace', 'alan turing'])",
          lambda: initials_of(["ada lovelace", "alan turing"]), ["AL", "AT"])
    check("count_by_grade([95, 92, 85, 60])",
          lambda: count_by_grade([95, 92, 85, 60]), {"A": 2, "B": 1, "F": 1})
    check("most_frequent(['a','b','a','c','a','b'])",
          lambda: most_frequent(["a", "b", "a", "c", "a", "b"]), "a")
    check("most_frequent(['a','b','b','a'])  (tie -> first to appear)",
          lambda: most_frequent(["a", "b", "b", "a"]), "a")
