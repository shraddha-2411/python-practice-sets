"""
SET 1 - FIND AND FIX THE BUG  (CS50P Weeks 0-2)

Each function below is SUPPOSED to do what its docstring says, but each has
exactly one logic bug. These are realistic beginner mistakes.

Your job:
  1. Read the function and its docstring.
  2. Find the bug and fix it (edit the function body).
  3. Run the file:  python3 set1/02_find_the_bug.py
  4. Every check should print PASS. If you see FAIL, keep fixing.

Do NOT edit the check() function or the __main__ block at the bottom.
"""


def double(n):
    """Return n multiplied by 2.  double(4) should give 8."""
    return n * 2        # BUG: this squares instead of doubling


def is_even(n):
    """Return True if n is even, False otherwise."""
    return n % 2 == 0     # BUG: this is actually testing for ODD


def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit.  Formula: f = c * 9/5 + 32.
    celsius_to_fahrenheit(100) should give 212.0"""
    return c * 9 / 5 + 32


def to_int(text):
    """Take a string of digits and return its integer value PLUS one.
    to_int('10') should give 11."""
    return int(text) + 1      


def count_vowels(word):
    """Return how many vowels (a, e, i, o, u) are in the lowercase word.
    count_vowels('education') should give 5."""
    count = 0
    for letter in word:
        if letter == "a" or letter =="e" or letter =="i" or letter =="o" or letter =="u":
            count += 1  

    return count


def grade(score):
    """Return 'pass' if score is 60 or above, otherwise 'fail'.
    grade(60) should be 'pass'."""
    if score >= 60:        
        return "pass"
    else:
        return "fail"


def last_item(items):
    """Return the last element of a non-empty list.
    last_item([10, 20, 30]) should give 30."""
    return items[len(items)-1]   


def sum_to(n):
    """Return the sum 1 + 2 + ... + n.  sum_to(5) should give 15."""
    total = 0
    for i in range(n+1):    
        total += i
    return total


# ---------------------------------------------------------------------------
# Checks. Do not edit below this line.
# ---------------------------------------------------------------------------
def check(label, func, expected):
    """Run func() safely. If it raises, that counts as a FAIL, not a crash,
    so every check below still runs and you see the whole picture each time."""
    try:
        got = func()
        status = "PASS" if got == expected else "FAIL"
        print(f"[{status}] {label}: got {got!r}, expected {expected!r}")
    except Exception as error:
        print(f"[FAIL] {label}: raised {type(error).__name__}: {error}")


if __name__ == "__main__":
    check("double(4)", lambda: double(4), 8)
    check("is_even(4)", lambda: is_even(4), True)
    check("is_even(7)", lambda: is_even(7), False)
    check("celsius_to_fahrenheit(100)", lambda: celsius_to_fahrenheit(100), 212.0)
    check("to_int('10')", lambda: to_int("10"), 11)
    check("count_vowels('education')", lambda: count_vowels("education"), 5)
    check("count_vowels('xyz')", lambda: count_vowels("xyz"), 0)
    check("grade(60)", lambda: grade(60), "pass")
    check("grade(59)", lambda: grade(59), "fail")
    check("last_item([10, 20, 30])", lambda: last_item([10, 20, 30]), 30)
    check("sum_to(5)", lambda: sum_to(5), 15)
