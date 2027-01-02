#Enrollment in Git and Linux
git_students = {"Grace", "Felix", "ThankGod", "Kelechi", "Gordon"}
linux_students = {"Gordon", "Grace", "Tom", "Kelechi"}

# 1. Union
all_students = git_students | linux_students
print(f"Union (|): {sorted(all_students)}")

# 2. Intersection
both_courses = git_students.intersection(linux_students)
print(f"Intersection (&): {sorted(both_courses)}")

# 3. Difference
git_only = git_students - linux_students
print(f"Difference (-): {sorted(git_only)}")


