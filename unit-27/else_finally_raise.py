def recruitment():
    try:
        name = input("Enter your name here: ")
    except ValueError:
        print("Invalid input, enter your name")
    else:
        print(f"Name captured successfully.")
    finally:
        print("Name registered")

def recruitment_age():
    """Validate age for recruitment success"""
    age = int(input("Enter your age: "))
    if not isinstance(age, int) or age < 18 or age > 30:
        raise ValueError(f"Age {age} does not meet requirment. Age must be between 18 and 30 years")
    else:
        print(f"Age {age} meets requirement")

print("Process complete, congratulations")


