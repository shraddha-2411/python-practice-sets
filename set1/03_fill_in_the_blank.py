"""
SET 1 - FILL IN THE BLANK  (CS50P Weeks 0-2)

Each function has one or more ____ blanks. Replace every ____ so that the
function returns the value described in its docstring.

Your job:
  1. Replace each ____ with the right code.
  2. Run the file:  python3 set1/03_fill_in_the_blank.py
  3. Every check should print PASS.

NOTE: This file will NOT run until you replace the ____ blanks, because ____
is not valid Python. That is expected. Fill them in first.

Do NOT edit the check() function or the __main__ block at the bottom.
"""


def shout(text):
    """Return the text in ALL UPPERCASE.  shout('hi') -> 'HI'."""
    return text.upper()


def first_three(word):
    """Return the first three characters of word.  first_three('python') -> 'pyt'."""
    return word[0:3]


def add_numbers(a, b):
    """Take two strings of digits and return their numeric sum as an int.
    add_numbers('20', '22') -> 42  (NOT '2022')."""
    return int(a) + int(b)


def sign(n):
    """Return 'positive', 'negative', or 'zero' depending on n."""
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    else:
        return "zero"


def count_up_to(n):
    """Return a list [1, 2, ..., n].  count_up_to(4) -> [1, 2, 3, 4]."""
    result = []
    for i in range(1, n+1):
        result.append(i)
    return result


def total(numbers):
    """Return the sum of all numbers in the list, without using sum().
    total([3, 5, 2]) -> 10."""
    running = 0
    for value in numbers:
        running += value
    return running


def has_at_sign(email):
    """Return True if the string contains an '@', else False.
    has_at_sign('a@b.com') -> True.
    has_at_sign('ab.com') -> False.
    has_at_sign('asas@bsasa.com') -> True.
    
    
    
    """

    return "@" in email


def longest_word(words):
    """Return the longest string in the list.
    longest_word(['hi', 'hello', 'hey']) -> 'hello'."""
    best = words[0]
    for word in words:
        if len(word) > len(best):
            best = word
    return best


# ---------------------------------------------------------------------------
# Checks. Do not edit below this line.
# ---------------------------------------------------------------------------
def check(label, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"[{status}] {label}: got {got!r}, expected {expected!r}")


if __name__ == "__main__":
    check("shout('hi')", shout("hi"), "HI")
    check("first_three('python')", first_three("python"), "pyt")
    check("add_numbers('20', '22')", add_numbers("20", "22"), 42)
    check("sign(5)", sign(5), "positive")
    check("sign(-3)", sign(-3), "negative")
    check("sign(0)", sign(0), "zero")
    check("count_up_to(4)", count_up_to(4), [1, 2, 3, 4])
    check("total([3, 5, 2])", total([3, 5, 2]), 10)
    check("has_at_sign('a@b.com')", has_at_sign("a@b.com"), True)
    check("longest_word(['hi','hello','hey'])",
          longest_word(["hi", "hello", "hey"]), "hello")
