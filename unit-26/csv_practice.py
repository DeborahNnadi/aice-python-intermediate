import csv
departments = [
        {"course": "Agriculture", "duration": "4 years"},
        {"course": "Finance", "duration": "4 years"},
        {"course": "Medicine", "duration": "6 years"},
        {"course": "Human resources", "duration": "3years"},
    ]

with open("departments.csv", "w", newline="") as file:
    fieldnames = ["course", "duration"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(departments)

#Reading with csv.Dictreader
with open("departments.csv", "r") as file:
    reader = csv.DictReader(file)


    for row in reader:
        print(f"Course: {row['course']}, Duration: {row['duration']}")




