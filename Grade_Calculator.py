print("Student Grade Calculator")
student_name = input("Enter your name: ")
score1 = int(input("Enter 1st score: "))
score2 = int(input("Enter 2nd score: "))
score3 = int(input("Enter 3rd score: "))
average_score = round((score1 + score2 + score3) / 3)
grade = ""
if average_score >= 70:
    grade = "A"
elif average_score >= 60 and average_score <= 69:
    grade = "B"
elif average_score >= 50 and average_score <= 59:
    grade = "C"
else:
    grade = "F"

print(f"Student Name: {student_name} \nAverage Score: {average_score}\nGrade: {grade} ")
