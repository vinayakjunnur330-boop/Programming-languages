# n = int(input("enter the value of n :"))
# for i in range(n):
#     print(" * ")
names = []
all_marks = []

n = int(input("Enter number of students: "))

for s in range(n):
    print(f"\nStudent Details {s+1}")

    name = input("Enter student name: ")
    names.append(name)

    marks = []

    print("Enter 6 subject marks:")
    for i in range(6):
        mark = int(input(f"Enter mark {i+1}: "))
        marks.append(mark)

    # Bubble Sort in Descending Order
    for i in range(6):
        for j in range(5 - i):
            if marks[j] < marks[j + 1]:
                marks[j], marks[j + 1] = marks[j + 1], marks[j]

    all_marks.append(marks)

print("\n===== STUDENT REPORT =====")

for i in range(n):
    print(f"\nStudent Name: {names[i]}")
    print("Marks in Descending Order:", all_marks[i])