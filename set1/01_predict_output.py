"""
SET 1 - PREDICT THE OUTPUT  (CS50P Weeks 0-2)

For each question below:
  1. Read the code.
  2. Write down EXACTLY what you think it prints (every line, in order).
  3. ONLY THEN run this file to compare:  python3 set1/01_predict_output.py

Each question is wrapped in its own function so the output is clearly labelled.
Difficulty is mixed: some are warm-ups, a few are traps. Take your time.
"""


def q1():
    # Week 0: print with sep
    print("2026", "06", "28", sep="-")


def q2():
    # Week 0: are these numbers or strings?
    x = "5"
    y = "3"
    print(x + y)


def q3():
    # Week 0: three kinds of division
    print(10 / 4)
    print(10 // 4)
    print(10 % 4)


def q4():
    # Week 0: how does ** group?
    print(2 ** 2 ** 3)


def q5():
    # Week 0: chaining string methods
    name = "  bOb Smith  "
    print(name.strip().upper())


def q6():
    # Week 0: input() always returns a string... what does that do here?
    # (We simulate input by hard-coding what the user "typed".)
    typed = "10"
    result = typed * 3
    print(result)


def q7():
    # Week 1: only the first true branch runs
    score = 85
    if score >= 90:
        print("A")
    if score >= 80:
        print("B")
    if score >= 70:
        print("C")
    print("graded")


def q8():
    # Week 1: truthiness of different values
    print(bool(0), bool(""), bool("0"), bool(" "))


def q9():
    # Week 1: 'and' / 'or' with comparisons
    x = 5
    print(x > 0 and x < 10)
    print(x > 0 or x > 100)
    print(not x == 5)


def q10():
    # Week 1: 'in' checks substrings for strings
    email = "alice@example.com"
    print("@" in email)
    print("alice" in email)
    print("ALICE" in email)


def q11():
    # Week 2: range does not include its stop value
    total = 0
    for i in range(1, 5):
        total += i
    print(total)


def q12():
    # Week 2: range with a step
    for i in range(0, 10, 3):
        print(i, end=" ")
    print()  # newline at the end


def q13():
    # Week 2: continue vs break
    for n in range(1, 10):
        if n % 2 == 0:
            continue
        if n == 7:
            break
        print(n, end=" ")
    print()


def q14():
    # Week 2: slicing
    word = "programming"
    print(word[0:4])
    print(word[-3:])
    print(word[::-1])


def q15():
    # Week 2: iterating a dictionary loops over its KEYS
    ages = {"alice": 30, "bob": 25}
    for x in ages:
        print(x)


def q16():
    # Week 2 (TRAP): modifying a list while looping over it.
    # Think carefully. When does the loop stop?
    nums = [1, 2, 3]
    for n in nums:
        nums.append(n)
        if len(nums) >= 7:
            break
    print(nums)


def q17():
    # Week 0 (TRAP): a function with no return statement
    def greet(name):
        return f"Hi {name}"

    value = greet("Sam") + greet("Alex")  
    print(value)


def q18():
    # Week 2: nested loop
    for i in range(1, 4):
        for j in range(1, 4):
            if i != j:
                print(f"{i},{j}", end=" ")
    print()


# ---------------------------------------------------------------------------
# Runner: prints each question's label and its real output. Do not edit below.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    questions = [q1, q2, q3, q4, q5, q6, q7, q8, q9,
                 q10, q11, q12, q13, q14, q15, q16, q17, q18]
    for func in questions:
        print(f"--- {func.__name__.upper()} ---")
        func()
        print()
