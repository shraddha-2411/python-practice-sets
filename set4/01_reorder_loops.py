"""
SET 4, RUNG 1 - REORDER THE LOOP  (Parsons problems)  (CS50P Weeks 0-2)

This rung trains the ONE thing that trips you up most: getting the parts of a
loop in the right ORDER and at the right INDENTATION.

For each function, the correct lines are given to you - but SCRAMBLED and with
no indentation. Your job is NOT to invent code. Your job is to:
  1. Put the lines in the right order.
  2. Indent them correctly (what goes INSIDE the loop vs after it?).
Then replace the `return None` placeholder with your reordered body.

The "shape" of almost every loop is the same, and that is the point:
    set up an accumulator   (BEFORE the loop)
    for each item:          (the loop header)
        maybe check it      (inside)
        update accumulator  (inside)
    return the result       (AFTER the loop)

Run it:  python3 set4/01_reorder_loops.py   -> aim for all PASS.

CHECKPOINT: getting all of these green means your loop instincts are solid.
This is a safe place to stop if you are tired.
"""


def p1_total(numbers):
    """Return the sum of all the numbers.  p1_total([3, 5, 2]) -> 10.

    Reorder + indent these four lines to form the body:
        for n in numbers:
        return total
        total = 0
        total += n
    """
    return None  # replace this line with your reordered body


def p2_count_evens(numbers):
    """Return how many numbers are even.  p2_count_evens([1, 2, 3, 4, 6]) -> 3.

    Reorder + indent these five lines (one is INSIDE the if):
        count += 1
        for n in numbers:
        return count
        if n % 2 == 0:
        count = 0
    """
    return None  # replace this line with your reordered body


def p3_largest(numbers):
    """Return the biggest number (assume the list is not empty).
    p3_largest([3, 9, 2, 7]) -> 9.

    Reorder + indent these five lines:
        best = numbers[0]
        if n > best:
        return best
        best = n
        for n in numbers:
    """
    return None  # replace this line with your reordered body


def p4_long_words(words):
    """Return a NEW list of the words with 5 or more letters.
    p4_long_words(['hi', 'hello', 'hey', 'howdy']) -> ['hello', 'howdy'].

    Reorder + indent these five lines:
        result.append(word)
        for word in words:
        result = []
        return result
        if len(word) >= 5:
    """
    return None  # replace this line with your reordered body


def p5_count_increases(numbers):
    """Return how many times a number is bigger than the one right before it.
    p5_count_increases([1, 3, 2, 5, 4]) -> 2.

    Reorder + indent these five lines (note the range starts at 1):
        if numbers[i] > numbers[i - 1]:
        count = 0
        for i in range(1, len(numbers)):
        return count
        count += 1
    """
    return None  # replace this line with your reordered body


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
    check("p1_total([3, 5, 2])", lambda: p1_total([3, 5, 2]), 10)
    check("p1_total([])", lambda: p1_total([]), 0)
    check("p2_count_evens([1,2,3,4,6])", lambda: p2_count_evens([1, 2, 3, 4, 6]), 3)
    check("p3_largest([3,9,2,7])", lambda: p3_largest([3, 9, 2, 7]), 9)
    check("p4_long_words(['hi','hello','hey','howdy'])",
          lambda: p4_long_words(["hi", "hello", "hey", "howdy"]), ["hello", "howdy"])
    check("p5_count_increases([1,3,2,5,4])",
          lambda: p5_count_increases([1, 3, 2, 5, 4]), 2)
