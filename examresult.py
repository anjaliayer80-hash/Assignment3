
subjects = ["Nepali", "English", "Maths", "Science", "Computer"]

total_points = 0
ng_count = 0

for subject in subjects:

    marks = int(input(subject + " marks: "))

    if marks >= 90:
        grade = "A+"
        point = 4.0

    elif marks >= 80:
        grade = "A"
        point = 3.6

    elif marks >= 70:
        grade = "B+"
        point = 3.2

    elif marks >= 60:
        grade = "B"
        point = 2.8

    elif marks >= 50:
        grade = "C+"
        point = 2.4

    elif marks >= 40:
        grade = "C"
        point = 2.0

    elif marks >= 35:
        grade = "D"
        point = 1.6

    else:
        grade = "NG"
        point = 0.0
        ng_count = ng_count + 1

    print(subject, "grade", grade, "point", point)

    total_points = total_points + point

# Calculate GPA
gpa = total_points / len(subjects)

if ng_count > 0:
    print("Student is Not Graded in", ng_count, "subject(s)")

else:
    if gpa >= 3.6:
        overall = "A+"
    elif gpa >= 3.2:
        overall = "A"
    elif gpa >= 2.8:
        overall = "B+"
    elif gpa >= 2.4:
        overall = "B"
    elif gpa >= 2.0:
        overall = "C+"
    elif gpa >= 1.6:
        overall = "C"
    else:
        overall = "D"

    print("GPA:", round(gpa, 2), "Overall grade:", overall)
