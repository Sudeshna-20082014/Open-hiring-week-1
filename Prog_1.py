n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)

    name = input("Enter student name: ")

    total = 0

    for j in range(5):
        mark = int(input("Enter mark for subject " + str(j + 1) + ": "))
        total += mark

    average = total / 5

    print("\nName:", name)
    print("Total Marks:", total)
    print("Average:", average)

    if average >= 90:
        print("Grade: A")
    elif average >= 75:
        print("Grade: B")
    elif average >= 60:
        print("Grade: C")
    elif average >= 50:
        print("Grade: D")
    else:
        print("Grade: F")

    if average >= 50:
        print("Result: PASS")
    else:
        print("Result: FAIL")
