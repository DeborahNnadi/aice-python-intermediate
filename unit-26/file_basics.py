toddlers = [
            { "name": "Grace", "age": 2},
            {"name": "Matt", "age": 1},
            {"name": "Kane", "age": 3},
            {"name": "Timothy", "age": 2},
            {"name": "Will", "age": 2},
]

with open("creche_list.txt", "w") as file:
    for toddler in toddlers:
        file.write(str(toddler) + "\n")
#Readline
with open("creche_list.txt", "r") as file:
    toddlers = file.readlines()
    for toddler in toddlers:
        print(toddler)

