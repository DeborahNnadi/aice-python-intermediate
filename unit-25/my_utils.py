#my_utils.py - custom utility module
SCHOOL_NAME = "FLOURISH"
PASS_MARK = 40
DISTINCTION = 90

def get_grade(mark):
    """Return the letter grade for a given mark."""
    if mark >= DISTINCTION:
        return "A+"
    elif mark >= 50:
        return "B-"
    elif mark >= PASS_MARK:
        return "C-"
    else:
        return "F9"

def format_name(name):
    """Strip whitespace and apply title case to a name."""
    return name.strip().title()

def calculate_average(mark):
    """Return the average of a list of marks, or 0 if empty."""
    if not mark:
        return 0
    return sum(mark) / len(mark)

