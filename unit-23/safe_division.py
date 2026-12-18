def safe_divide(a, b):
    if b == 0:
        return None, "Cannot divide by zero."
    return a/b, None

result, error = safe_divide(100, 25)
if error:
    print(f"Error: {error}")
else:
    print(f"Result: {result}")

