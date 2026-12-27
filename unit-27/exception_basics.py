def safe_divide(num1, num2):
    try:
        return num1 / num2
    except ZeroDivisionError:
        return "Error, cannot divide by zero."

def safe_convert(value):
    try:
        return int(value)
    except ValueError:
        return f"Error: cannot convert '{value}' to an integer."

def safe_list_access(items, index):
    try:
        return items[index]
    except IndexError:
        return f"Error: Index {index} is out of range."

print(safe_divide(20, 5))
print(safe_divide(100, 0))
print(safe_convert("56"))
print(safe_convert("ninety"))



