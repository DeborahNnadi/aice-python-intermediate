import my_utils

candidates = [
        {"name": "Tolu amado", "score": 87},
        {"name": "tolani ghUid", "score": 34},
        {"name": "aLiyu NuHu", "score": 97},
        {"name": "Basirat bRoudhi", "score": 56},
]

for persons in candidates:
    clean_name = my_utils.format_name(persons["name"])
    grade = my_utils.get_grade(persons["score"])
    status = "Pass" if persons["score"] >= my_utils.PASS_MARK else "Fail"
    print(f"{clean_name : <18} | {persons["score"]:>3} | {grade} | {status}")


