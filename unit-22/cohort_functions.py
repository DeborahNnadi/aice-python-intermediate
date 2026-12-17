def get_grade(score):
    if score >= 70:
        return "A+"
    elif score >= 60:
        return "B+"
    elif score >= 50:
        return "C-"
    else:
        return "F9"

def student_result(student):
    grade = get_grade(student["score"])
    return f'{student["name"]}: {student["score"]}% -  Grade: {grade}'


def display_student_report(student):
    result = student_result(student)
    print(result)


students = [
        {"name": "Deborah Nnadi", "score": 72},
        {"name": "Kelechi Horgans", "score": 67},
        {"name": "Diallo Vica", "score": 45},
        {"name": "Tika langu", "score": 54},
        ]

for student in students:
    display_student_report(student)


