"""
SET 4, RUNG 2 - MODIFY A WORKING PROGRAM  (CS50P Weeks 0-2)

Every function below ALREADY WORKS. Run the file first and watch it print real
output - nothing is broken yet. Your job is to CHANGE each function to meet a
new requirement written in its docstring under "YOUR CHANGE".

This is how real programming usually feels: you rarely start from a blank file.
You read code that works, understand its shape, and extend it. Because it runs
from the start, you get instant feedback every time you tweak something.

Workflow:
  1. Run it:  python3 set4/02_modify_program.py  - see the current output.
  2. Read one function and its "YOUR CHANGE".
  3. Make the change, run again, watch the result move toward PASS.

The checks at the bottom expect the MODIFIED behaviour, so they FAIL until you
make each change. That is expected - they are your target.

CHECKPOINT: each function is independent. Green them one at a time; stop whenever.
"""


def greet_all(names):
    """Currently returns a list of "Hello, NAME" greetings.
    YOUR CHANGE: make each greeting "Hello, NAME!" (add an exclamation mark).
    greet_all(['Ada', 'Bob']) should become ['Hello, Ada!', 'Hello, Bob!'].
    """
    result = []
    for name in names:
        result.append("Hello, " + name)   # <-- change what gets appended
    return result


def sum_list(numbers):
    """Currently returns the sum of ALL numbers.
    YOUR CHANGE: sum only the numbers that are GREATER THAN 10.
    sum_list([5, 20, 8, 30]) should become 50  (just 20 + 30).
    """
    total = 0
    for n in numbers:
        total += n                          # <-- add a condition before adding
    return total


def first_letters(words):
    """Currently returns a string of the FIRST letter of each word.
    YOUR CHANGE: return the LAST letter of each word instead.
    first_letters(['cat', 'dog']) should become 'tg'  (was 'cd').
    Hint: the last character of a word is word[-1].
    """
    result = ""
    for word in words:
        result += word[0]                   # <-- which index is the last letter?
    return result


def label_scores(scores):
    """Currently labels each score 'pass' if >= 60, else 'fail'.
    YOUR CHANGE: add a third label - 'distinction' for scores of 90 or above.
    label_scores([95, 70, 40]) should become ['distinction', 'pass', 'fail'].
    Hint: check the highest cutoff FIRST in your if/elif chain.
    """
    result = []
    for score in scores:
        if score >= 60:
            result.append("pass")
        else:
            result.append("fail")
    return result


def count_per_word(sentence):
    """Currently counts how many WORDS are in the sentence.
    YOUR CHANGE: return a dict mapping each word to how many LETTERS it has.
    count_per_word('hi bye') should become {'hi': 2, 'bye': 3}.
    Hint: loop the words, and for each one store its len() in a dict.
    """
    words = sentence.split()
    count = 0
    for word in words:
        count += 1
    return count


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
    check("greet_all(['Ada', 'Bob'])",
          lambda: greet_all(["Ada", "Bob"]), ["Hello, Ada!", "Hello, Bob!"])
    check("sum_list([5, 20, 8, 30])", lambda: sum_list([5, 20, 8, 30]), 50)
    check("first_letters(['cat', 'dog'])",
          lambda: first_letters(["cat", "dog"]), "tg")
    check("label_scores([95, 70, 40])",
          lambda: label_scores([95, 70, 40]), ["distinction", "pass", "fail"])
    check("count_per_word('hi bye')",
          lambda: count_per_word("hi bye"), {"hi": 2, "bye": 3})
