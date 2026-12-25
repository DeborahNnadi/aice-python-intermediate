import csv
departments = [
        {"course": "Agriculture", "duration": "4 years"},
        {"course": "Finance", "duration": "4 years"},
        {"course": "Medicine", "duration": "6 years"},
        {"course": "Human resources", "duration": "3years"},
    ]

with open("departments.csv", "w") as file:
    #write the header row

    file.write("course, duration\n")
    #write each department record

    for department in departments:
        line = f"{department['course']}, {department['duration']}\n"
        file.write(line)

print("csv file written.")


