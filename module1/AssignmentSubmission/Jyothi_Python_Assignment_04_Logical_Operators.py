# Student Exam Eligibility
# A school allows a student to pass only when academic performance and attendance are both acceptable.
# Take marks in Maths, Science and English and calculate the average.
# Take attendance percentage.
# If average is at least 40 and attendance is at least 75, print PASS - Eligible.
# Otherwise print Not Eligible.
# Also print total marks, rounded average and attendance.
# Add an elif : if average is at least 40 but attendance is below 75, print Academically passed, attendance
# shortage.

# student_name = input("Enter Student Name: ")
# maths_marks = int(input("Enter Maths Marks: "))
# science_marks = int(input("Enter Science Marks: "))
# english_marks = int(input("Enter English Marks: "))
# total_marks = maths_marks + science_marks + english_marks
# print(total_marks)
# average_marks = total_marks / 3
# print(average_marks)
# print("rounded average =",round(average_marks,2))
# attendance_percentage = int(input("Enter attendance percentage: "))
# if average_marks>40 and attendance_percentage>75:
#     print("PASS - Eligible")
# elif average_marks>40 and attendance_percentage<75:
#     print("Academically passed, attendance shortage.")
# else:
#     print("Not Eligible.")

# Loan Pre-Eligibility Checker
# A bank performs a simple preliminary eligibility check before processing a loan application.
# Take applicant age, monthly salary and credit score.
# Approve the preliminary check only if age is at least 21, salary is at least 30,000 and credit score is at least 700.
# If age and salary qualify but credit score is below 700, print Credit score needs improvement.
# Otherwise print Not eligible for preliminary check.
# Print all three entered values in the final summary.

age = int(input("Enter your age: "))
salary = float(input("Enter your salary: "))
credit_score = float(input("Enter your credit score: "))
print("Your age is", age)
print("Your salary is", salary)
print("Your credit score is", credit_score)
if age >= 21 and salary>=30000 and credit_score>=700:
    print("Preliminary Check Approved")
elif age>=21 and salary>=30000 and credit_score<700:
    print("Credit score needs improvement.")
else:
    print("Not eligible for preliminary check.")
