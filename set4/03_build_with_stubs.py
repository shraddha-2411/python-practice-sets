"""
SET 4, RUNG 3 - BUILD A WHOLE PROGRAM FROM STUBS  (CS50P Weeks 0-2)

Now you build a COMPLETE program - but it is already broken into named pieces
for you. This is the big idea of programming: a program too big to write at once
becomes easy when you split it into small functions, write each one on its own,
and then wire them together.

THE PROGRAM: a gradebook report. You are given a list of students, where each
student is a dict like {"name": "Ada", "scores": [90, 80, 100]}. The program
turns that into a readable report.

It is already decomposed into 4 small helper functions plus a main() that wires
them together. main() is WRITTEN FOR YOU (read it - it shows how the pieces fit).
Your job is to fill in the 4 helpers. Each is a Set-3 pattern you already know.

Workflow:
  1. Read main() to see how the helpers are used together.
  2. Fill in the helpers ONE AT A TIME, from top to bottom.
  3. Run it:  python3 set4/03_build_with_stubs.py
     Each helper has its own check, so you get a PASS the moment one works -
     you do NOT have to finish everything before seeing progress.

CHECKPOINT: green the helpers in order. When all PASS, scroll to the bottom -
main() will print the finished report. That whole report is YOUR program working.
"""


def average(scores):
    """Return the average of a list of scores. average([90, 80, 100]) -> 90.0.
    PATTERN: accumulate a total, then divide by how many."""
    return None


def best_student(students):
    """Return the NAME of the student with the highest average.
    Each student is {"name": ..., "scores": [...]}.
    Use the average() helper above to score each student.
    """
    return None


def students_above(students, cutoff):
    """Return a NEW list of the NAMES of students whose average is >= cutoff.
    """
    return None


def format_line(name, avg):
    """Return one report line as a string: "Ada: 90.0".
    format_line("Ada", 90.0) -> "Ada: 90.0".
    PATTERN: build a string with an f-string. (Week 0.)"""
    return None


# ---------------------------------------------------------------------------
# main() is WRITTEN FOR YOU. Read it: this is how the 4 helpers fit together
# into one program. You do not need to edit it - just fill the helpers above.
# ---------------------------------------------------------------------------
def build_report(students, cutoff):
    """Wire the helpers together into a finished report (a list of strings)."""
    report = []
    for student in students:
        avg = average(student["scores"])              # uses average()
        report.append(format_line(student["name"], avg))   # uses format_line()
    report.append("Top student: " + best_student(students))     # uses best_student()
    report.append("Above " + str(cutoff) + ": " + ", ".join(students_above(students, cutoff)))
    return report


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


SAMPLE = [
    {"name": "Ada", "scores": [90, 80, 100]},
    {"name": "Bob", "scores": [60, 70, 80]},
    {"name": "Cy", "scores": [100, 100, 100]},
]

if __name__ == "__main__":
    check("average([90, 80, 100])", lambda: average([90, 80, 100]), 90.0)
    check("best_student(SAMPLE)", lambda: best_student(SAMPLE), "Cy")
    check("students_above(SAMPLE, 80)",
          lambda: students_above(SAMPLE, 80), ["Ada", "Cy"])
    check("format_line('Ada', 90.0)", lambda: format_line("Ada", 90.0), "Ada: 90.0")

    # Once the 4 helpers pass, this prints your finished program's output:
    print("\n--- Your gradebook report ---")
    try:
        for line in build_report(SAMPLE, 80):
            print(line)
    except Exception as error:
        print(f"(report not ready yet: {type(error).__name__}: {error})")
