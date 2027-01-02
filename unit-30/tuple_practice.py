information = ("Michael", "primary 5", "Davina schools", 10)

#Unpacking tuples into seperate variables
name, section, school, age = information
print(f"Name : {name}")
print(f"Section : {section}")
print(f"School : {school}")
print(f"Age : {age}")

#Swap two variables using the a,b = b,a

a = age
b = school
print(f"Before Swap: a={a}, b={b}")
a,b = b,a
print(f"After Swap: a={a}, b={b}")

#Using the in keyword to check 
print("Michael" in information)
print("Steve" in information)

