#Label each score as pass or fail
scores = [89, 56, 23, 14, 56, 90, 45]
results = ["Pass" if s >= 40 else "Fail" for s in scores]

print(results)

#Flatten a list of lists
nested = [[34, 45, 6], [55, 67, 34], [99, 23, 26]]
flat = [item for sublist in nested for item in sublist]

print(flat)

