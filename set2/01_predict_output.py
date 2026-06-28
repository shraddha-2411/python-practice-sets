"""
SET 2 - PREDICT THE OUTPUT  (CS50P Weeks 0-2)

Same difficulty as Set 1, but each snippet is LONGER. Every individual step is
still simple - there is just more to trace. Go line by line and keep track of
each variable's value as you read.

For each question:
  1. Read the code.
  2. Write down EXACTLY what you think it prints (every line, in order).
  3. ONLY THEN run this file to compare:  python3 set2/01_predict_output.py
"""


def q1():
    # A little receipt: walk two lists by index and keep a running total.
    items = ["apple", "bread", "milk"]
    prices = [3, 2, 4]
    total = 0
    for i in range(len(items)):
        name = items[i]
        price = prices[i]
        total += price
        print(f"{name}: ${price}")
    print(f"Total: ${total}")


def q2():
    # Build a string one character at a time based on even/odd.
    numbers = [1, 2, 3, 4, 5, 6]
    result = ""
    for n in numbers:
        if n % 2 == 0:
            result += "E"
        else:
            result += "O"
    print(result)
    print(len(result))


def q3():
    # Count how many times each letter appears, using a dictionary.
    letters = "banana"
    counts = {}
    for letter in letters:
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter] = 1
    print(counts)


def q4():
    # A nested loop that builds a triangle of stars.
    rows = 3
    for i in range(1, rows + 1):
        line = ""
        for j in range(i):
            line += "*"
        print(line)


def q5():
    # A helper function used to filter a list.
    def is_long(word):
        return len(word) >= 5

    words = ["hi", "hello", "hey", "howdy", "yo"]
    long_words = []
    for w in words:
        if is_long(w):
            long_words.append(w)
    print(long_words)
    print(len(long_words))


def q6():
    # A while loop that multiplies down to 1 (factorial of 5).
    n = 5
    factorial = 1
    while n > 0:
        factorial *= n
        n -= 1
    print(factorial)
    print(n)


def q7():
    # Split a sentence and find the longest word.
    sentence = "the quick brown fox"
    words = sentence.split()
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    print(longest)
    print(len(words))


def q8():
    # Sort names into passed / failed using a dictionary of scores.
    scores = {"alice": 90, "bob": 75, "carol": 60}
    passed = []
    failed = []
    for name in scores:
        if scores[name] >= 70:
            passed.append(name)
        else:
            failed.append(name)
    print("Passed:", passed)
    print("Failed:", failed)


def q9():
    # Skip negatives with continue, then compute an average.
    prices = [10, -5, 20, -3, 15]
    total = 0
    count = 0
    for p in prices:
        if p < 0:
            continue
        total += p
        count += 1
    print(total)
    print(count)
    print(total // count)


def q10():
    # Nested loops with break: search a multiplication table for 12.
    target = 12
    found = ""
    for i in range(1, 5):
        for j in range(1, 5):
            if i * j == target:
                found = f"{i} x {j}"
                break
        if found != "":
            break
    print(found)


def q11():
    # Title-case each name and build its initials.
    names = ["alice smith", "bob jones"]
    for name in names:
        formatted = name.title()
        initials = ""
        for word in formatted.split():
            initials += word[0]
        print(f"{formatted} ({initials})")


def q12():
    # Turn an inventory dictionary into a status report.
    inventory = {"apples": 5, "bananas": 0, "cherries": 12}
    report = []
    for item in inventory:
        qty = inventory[item]
        if qty == 0:
            status = "out of stock"
        elif qty < 10:
            status = "low"
        else:
            status = "ok"
        report.append(f"{item}: {status}")
    for line in report:
        print(line)


# ---------------------------------------------------------------------------
# Runner: prints each question's label and its real output. Do not edit below.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    questions = [q1, q2, q3, q4, q5, q6,
                 q7, q8, q9, q10, q11, q12]
    for func in questions:
        print(f"--- {func.__name__.upper()} ---")
        func()
        print()
