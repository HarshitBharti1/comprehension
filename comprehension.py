scores = [45, 78, 62, 49, 90, 55, 30, 88]

# 1. Passing scores
passing_scores = [s for s in scores if s >= 50]

# 2. Convert passing scores to grades
grades = ['A' if s >= 80 else 'B' if s >= 60 else 'C' for s in passing_scores]

# 3. Count passed students
passed_count = len(passing_scores)

print("Passing Scores:", passing_scores)
print("Grades:", grades)
print("Number of Students Passed:", passed_count)
