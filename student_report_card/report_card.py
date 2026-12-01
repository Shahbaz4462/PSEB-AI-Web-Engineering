# PSEB AI Web Engineering - Project
# Student Report Card
# Muhammad Shahbaz - IUB (SE 4M)

def get_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

def subject_result(marks):
    if marks >= 40:
        return "Pass"
    else:
        return "Fail"

subjects = ["English", "Urdu", "Maths", "Computer", "Science"]
report = {}

student_name = input("Enter student name: ")

for subject in subjects:
    marks = int(input("Enter marks for " + subject + " (out of 100): "))
    while marks < 0 or marks > 100:
        print("Marks should be between 0 and 100. Try again.")
        marks = int(input("Enter marks for " + subject + " (out of 100): "))
    report[subject] = marks

total = 0
for marks in report.values():
    total = total + marks

percentage = total / len(subjects)
grade = get_grade(percentage)

if percentage >= 40:
    overall = "Pass"
else:
    overall = "Fail"

print()
print("=" * 40)
print("        STUDENT REPORT CARD")
print("=" * 40)
print("Student Name:", student_name)
print("-" * 40)
for subject, marks in report.items():
    print(subject + ":", marks, "-", subject_result(marks))
print("-" * 40)
print("Total Marks:", total, "/", len(subjects) * 100)
print("Percentage:", percentage, "%")
print("Grade:", grade)
print("Overall Result:", overall)
print("=" * 40)
