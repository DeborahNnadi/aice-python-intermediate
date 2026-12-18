def analyse(numbers):
    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)
    return minimum, maximum, average #returns a tuple

scores = [10, 40, 60, 20, 80, 50, 30,90]
lowest, highest, average = analyse(scores)
print(f"Lowest score: {lowest}")
print(f"Highest score: {highest}")
print(f"Average Score: {average}")


