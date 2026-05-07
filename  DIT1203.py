name = input("Enter student name: ")
student_id = input("Enter student ID: ")
course = input("Enter course: ")
score = int(input("Enter score: "))

if score < 0 or score > 100:
    print("Invalid Score")
else:
    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    elif score >= 40:
        grade = "D"
    else:
        grade = "F"

    print("\n--- Student Record ---")
    print("Name:", name)
    print("ID:", student_id)
    print("Course:", course)
    print("Score:", score)
    print("Grade:", grade)