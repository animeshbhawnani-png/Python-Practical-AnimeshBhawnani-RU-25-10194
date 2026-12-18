# Name: Animesh Bhawnani
# Roll Number: RU-25-10194
# Unit: 1 | Question: 1.3 - Immutable Student Gradebook Analytics

n = int(input("Enter number of students: "))
students = ()

for i in range(n):
    roll = input("Enter roll number: ")
    name = input("Enter name: ")
    marks = ()

    for j in range(4):
        m = int(input(f"Enter subject {j+1} marks: "))
        marks += (m,)

    students += ((roll, name, marks),)

highest = -1
lowest = 101
passed = 0
totals = [0, 0, 0, 0]
rank = ()

print("\nRoll\tName\tTotal\tPercentage\tGrade")

for roll, name, marks in students:
    total = sum(marks)
    per = total / 4

    if min(marks) < 40:
        grade = "F"
    elif per >= 80:
        grade = "A"
    elif per >= 70:
        grade = "B"
    elif per >= 60:
        grade = "C"
    else:
        grade = "D"

    if min(marks) >= 40:
        passed += 1

    if per > highest:
        highest = per
        topper = name

    if per < lowest:
        lowest = per
        low = name

    for j in range(4):
        totals[j] += marks[j]

    rank += ((per, name),)

    print(f"{roll}\t{name}\t{total}\t{per:.2f}%\t\t{grade}")

print("\nTopper:", topper, highest, "%")
print("Lowest scorer:", low, lowest, "%")
print("Passed all subjects:", passed)

for i in range(4):
    print(f"Subject {i+1} average: {totals[i]/n:.2f}")

rank = sorted(rank, reverse=True)
names = ()

for per, name in rank:
    names += (name,)

print("Ranked names:", names)