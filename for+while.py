number_students = int(input("How many students? "))
min_grade = 100
max_grade = 0
sum_grade = 0
for i in range(1,number_students + 1):
    grade = int(input("Grade: "))
    while grade < 0 or grade > 100:
        grade = int(input("enter a valid grade"))
    if grade > max_grade:
        max_grade = grade
    elif grade < min_grade:
        min_grade = grade
    sum_grade+= grade
print("max grade: ", max_grade," min grade: ",
      min_grade," average grade: ", (sum_grade/number_students))