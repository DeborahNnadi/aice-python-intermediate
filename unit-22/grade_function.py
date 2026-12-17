def grade(score):
    if score >= 60:
        return "A+"
    elif score >= 50:
        return "C-"
    else:
        return "F9"
print("Score: 45, Grade:",grade(45))
print("Score: 65, Grade:",grade(65))
print("Score: 56, Grade:",grade(56))


