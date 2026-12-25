import os


with open("information.txt", "w") as file:
    file.write("name: Chisom anya, course: Agriculture\n")
    file.write("name: Mila Hura, course: Dentistry\n")

#Append without overwriting
with open("information.txt", "a") as file:
    file.write("name: Dani Mani, course: Political science\n")
    file.write("name: Yousef Hussaini, course: Medicine\n")

#Check if file exists
if os.path.exists("information.txt"):
    with open("information.txt", "r") as file:
        information = file.readlines()
    print("All information in the file:")
    for info in information:
        print(info.strip())

if os.path.exists("information.txt"):
    print("File exists")
else:
    print("The file does not exist")


