"""
SET 2 - FIND AND FIX THE BUG  (CS50P Weeks 0-2)

Same difficulty as Set 1, but each function is LONGER. Each one still has
exactly ONE logic bug - the extra lines are correct and there to read through.
The bug is a realistic beginner mistake.

Your job:
  1. Read the function and its docstring.
  2. Find the one bug and fix it (edit the function body).
  3. Run the file:  python3 set2/02_find_the_bug.py
  4. Every check should print PASS.

Do NOT edit the check() function or the __main__ block at the bottom.
"""


def running_max(numbers):
    """Return the largest number in a non-empty list.
    running_max([3, 9, 2, 7]) should give 9."""
    biggest = numbers[0]
    for n in numbers:
        if n < biggest:          # BUG: this keeps the SMALLEST, not the largest
            biggest = n
    return biggest


def count_words(sentence):
    """Return how many words are in the sentence (words are separated by spaces).
    count_words('the quick brown fox') should give 4."""
    words = sentence.split()
    total = 0
    for word in words:
        total += word            # BUG: adds the word (a string), not 1
    return total


def average(numbers):
    """Return the average (mean) of a non-empty list of numbers.
    average([2, 4, 6]) should give 4.0."""
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers) + 1   # BUG: the + 1 does not belong here


def first_even(numbers):
    """Return the first even number in the list, or -1 if there are none.
    first_even([3, 5, 8, 10]) should give 8."""
    for n in numbers:
        if n % 2 == 0:
            return n
        else:
            return -1            # BUG: returns -1 after the FIRST odd number,
                                 #      instead of checking the whole list
    return -1


def build_acronym(words):
    """Return the uppercase first letter of each word, joined together.
    build_acronym(['hyper', 'text', 'markup']) should give 'HTM'."""
    acronym = ""
    for word in words:
        acronym += word[1]       # BUG: index 1 is the SECOND letter, not the first
    return acronym.upper()


def count_in_stock(inventory):
    """Given a dict of item -> quantity, return HOW MANY items are in stock
    (quantity greater than 0).
    count_in_stock({'a': 3, 'b': 0, 'c': 5}) should give 2."""
    count = 0
    for item in inventory:
        quantity = inventory[item]
        if quantity >= 0:        # BUG: 0 means out of stock; should be > 0
            count += 1
    return count


def repeat_each(text):
    """Return the text with each character doubled.
    repeat_each('abc') should give 'aabbcc'."""
    result = ""
    for char in text:
        result = char * 2        # BUG: overwrites instead of building up
    return result


def grade_letter(score):
    """Return 'A' for 90+, 'B' for 80-89, 'C' for 70-79, else 'F'.
    grade_letter(85) should give 'B'."""
    if score >= 90:
        return "A"
    elif score >= 70:            # BUG: this catches 80-89 too, so 'B' never happens
        return "C"
    elif score >= 80:
        return "B"
    else:
        return "F"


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
    check("running_max([3, 9, 2, 7])", lambda: running_max([3, 9, 2, 7]), 9)
    check("count_words('the quick brown fox')",
          lambda: count_words("the quick brown fox"), 4)
    check("average([2, 4, 6])", lambda: average([2, 4, 6]), 4.0)
    check("first_even([3, 5, 8, 10])", lambda: first_even([3, 5, 8, 10]), 8)
    check("first_even([1, 3, 5])", lambda: first_even([1, 3, 5]), -1)
    check("build_acronym(['hyper','text','markup'])",
          lambda: build_acronym(["hyper", "text", "markup"]), "HTM")
    check("count_in_stock({'a':3,'b':0,'c':5})",
          lambda: count_in_stock({"a": 3, "b": 0, "c": 5}), 2)
    check("count_in_stock({'a':0,'b':0})",
          lambda: count_in_stock({"a": 0, "b": 0}), 0)
    check("repeat_each('abc')", lambda: repeat_each("abc"), "aabbcc")
    check("grade_letter(85)", lambda: grade_letter(85), "B")
    check("grade_letter(95)", lambda: grade_letter(95), "A")
    check("grade_letter(72)", lambda: grade_letter(72), "C")
    check("grade_letter(50)", lambda: grade_letter(50), "F")
