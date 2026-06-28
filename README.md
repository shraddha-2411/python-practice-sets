# Python Practice - CS50P Weeks 0-2

Exercises to strengthen Python fundamentals by predicting, fixing, and completing code.

Everything here stays inside what CS50's "Introduction to Programming with Python" covers in **Week 0, Week 1, and Week 2**.
Nothing uses material from Week 3 onward.

## Where to start

If you have already done **Set 1**, the recommended path from here is:

> **Set 3 (learn the patterns) → Set 4 (build from scratch).**

That is the fastest route to the real goal: being able to write a whole program yourself, not just read or fix one.

- **Set 1** - reading, tracing, and fixing code. (You have done this.)
- **Set 2** - *optional.* More of the same skills as Set 1, just longer snippets. Treat it as a warm-up if you ever feel rusty at tracing; otherwise skip it and go to Set 3.
- **Set 3** - the pattern toolbox. The reusable shapes (count, filter, tally, find-the-best...) that every program is built from.
- **Set 4** - the build-from-scratch ladder. Climbs from "reorder given code" to "write it from a blank page." This is the one that targets building your own programs.

## Scope (what is fair game)

**Week 0 - Functions & Variables**
- `print()` with `sep` and `end`, `input()` (always returns a string)
- Types: `str`, `int`, `float`, `bool`
- Conversions: `int()`, `float()`, `str()`, `round()`
- Math: `+ - * /`, `//` (floor), `%` (modulo), `**` (power)
- Strings: concatenation, `*` repetition, f-strings, `.strip()`, `.lower()`, `.upper()`, `.title()`, `.replace()`, `.split()`
- Defining functions: `def`, parameters, `return`, the fact that no `return` means `None`

**Week 1 - Conditionals**
- Comparisons: `> < >= <= == !=`
- Boolean logic: `and`, `or`, `not`, the `bool` type
- `if` / `elif` / `else`, nested conditionals
- `in` for substring and membership tests
- `match` / `case`

**Week 2 - Loops**
- `while` and `for`
- `range()`, `len()`
- Lists and `.append()`, indexing, slicing
- Dictionaries (`dict`), iterating over them
- `break`, `continue`, nested loops
- `None`

**Not yet covered (do not worry about these):** `try`/`except`, importing libraries, `enumerate()`, `zip()`, comprehensions, tuples/sets, file I/O, classes.

## The exercises

| File | Type | What to do |
|------|------|------------|
| `set1/01_predict_output.py` | Predict the output | Write your guess for each question on paper, then run the file to check. |
| `set1/02_find_the_bug.py` | Find and fix the bug | Each function has a logic bug. Fix it, then run the file. All checks should say `PASS`. |
| `set1/03_fill_in_the_blank.py` | Fill in the blank | Replace each `____` so the output matches the comment, then run the file. |
| `set1/ANSWERS.md` | Answer key | Full answers with explanations. Look only after you have tried. |

**Set 2 (optional).** Same three exercise types at the **same difficulty as Set 1**, just with **longer** snippets to trace. Since you have already done Set 1 and the next real step is building your own code (Sets 3 and 4), Set 2 is **not required** - it is here as a tracing warm-up if you want extra reps. If you do dip in, `02_find_the_bug.py` is the most worthwhile part (debugging is a skill you will use forever); the other two overlap heavily with Set 1.

| File | Type | What to do |
|------|------|------------|
| `set2/02_find_the_bug.py` | Find and fix the bug (most useful) | Each (longer) function has one logic bug. Fix it until all checks say `PASS`. |
| `set2/01_predict_output.py` | Predict the output | Trace each program line by line, write your guess, then run to check. |
| `set2/03_fill_in_the_blank.py` | Fill in the blank | Replace each `____` so all checks say `PASS`. |
| `set2/ANSWERS.md` | Answer key | Full answers with explanations. Look only after you have tried. |

**Set 3 is different** - it is not a test, it is a **toolbox**. Sets 1 and 2 check whether you understand code; Set 3 hands you the common reusable patterns (counting, filtering, tallying with a dict, finding the best, walking two lists, and so on) so that when you face a new problem you spend your thinking on the **logic**, not on "how do I even write this?". Read the catalog, keep the cheat sheet open, then apply the patterns in `practice.py`.

| File | Type | What to do |
|------|------|------------|
| `set3/patterns.py` | Pattern catalog (runnable) | Read top to bottom, then run it to see every pattern in action. Reference, not a quiz. |
| `set3/PATTERNS.md` | Cheat sheet | Glanceable templates + a "what shape is this problem?" lookup table. Keep it open while solving. |
| `set3/practice.py` | Apply the patterns | Fill in each empty function using the hinted pattern, until all checks say `PASS`. |
| `set3/ANSWERS.md` | Answer key | Reference solutions. Look only after you have tried. |

**Set 4 is the bridge to building from scratch.** This is the hard transition: going from "I can fill in code" to "I can write a whole program starting from a blank file". It is built as a **fading ladder** - each rung hands you less help than the last, so by the end you are decomposing a problem and writing it yourself. Do the rungs **in order**; that order is the whole point.

| File | Rung | What you get | What you do |
|------|------|--------------|-------------|
| `set4/01_reorder_loops.py` | 1. Reorder | Correct loop lines, but **scrambled** | Put them in the right order and indentation. Drills loops specifically. |
| `set4/02_modify_program.py` | 2. Modify | A program that **already runs** | Change it to meet a new spec; watch the output move. |
| `set4/03_build_with_stubs.py` | 3. Stubs | A whole program split into named stubs + a written `main()` | Fill the stubs; see how small functions wire into one program. |
| `set4/04_plan_then_build.py` | 4. Plan | Only a goal + a blank PLAN box | Write your own step plan first, then code it. No pattern hints. |
| `set4/05_capstone.py` | 5. Blank page | Just a one-line goal + examples | Build each from an empty function. You decide all the structure. |
| `set4/ANSWERS.md` | - | Answer key | Reference solutions. Look only after you have genuinely tried. |

Every rung still gives `PASS`/`FAIL` feedback per function, so you are never stuck staring at a blank screen with no idea if you are close. Each file notes a **safe checkpoint** to stop at if you are tired - Set 4 is meant to be done over several short sessions, not one marathon.

## How to run

```bash
# Set 1
python3 set1/01_predict_output.py
python3 set1/02_find_the_bug.py
python3 set1/03_fill_in_the_blank.py

# Set 2 (longer snippets, same difficulty)
python3 set2/01_predict_output.py
python3 set2/02_find_the_bug.py
python3 set2/03_fill_in_the_blank.py

# Set 3 (pattern toolbox)
python3 set3/patterns.py     # read + run the catalog
python3 set3/practice.py     # apply the patterns, aim for all PASS

# Set 4 (build from scratch - do the rungs IN ORDER)
python3 set4/01_reorder_loops.py
python3 set4/02_modify_program.py
python3 set4/03_build_with_stubs.py
python3 set4/04_plan_then_build.py
python3 set4/05_capstone.py
```

## How to use this well

1. For predict-output, commit to an answer **before** running. A wrong guess you thought hard about teaches more than a right one you rushed.
2. When something surprises you, do not just read the answer. Change one thing in the snippet, run it again, and see if the new result matches your new theory.
3. The difficulty is mixed on purpose. Some questions are warm-ups, a few are genuine traps. Getting a trap wrong is the point.
4. For Set 4, **write the plan before the code** on the later rungs, and build one small piece at a time - run after each piece so you always know whether you are on track. Do not jump to the capstone; the early rungs are what make the blank page feel manageable.
