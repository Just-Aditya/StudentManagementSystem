from Manager import StudentManager

student = StudentManager()

while True:

    print("\nWelcome to the Students Management System!")

    print("""
Press 1 Add Student
Press 2 View All
Press 3 Search by Roll
Press 4 Update Marks
Press 5 Delete
Press 6 Find Topper
Press 7 Class Average
Press 8 Save & Exit
""")

    try:

        num = int(input("Enter your choice: "))

        match num:

            case 1:

                name = input("Enter the student name: ")

                roll = int(input("Enter the roll no: "))

                score = int(input("Enter the score: "))

                student.AddStudent(name, roll, score)

            case 2:

                print(student.ViewAll())

            case 3:

                roll = int(input("Enter the roll no to search: "))

                print(student.Search(roll))

            case 4:

                roll = int(input("Enter the roll no: "))

                score = int(input("Enter new marks: "))

                student.update(roll, score)

            case 5:

                roll = int(input("Enter the roll no: "))

                student.delete(roll)

            case 6:

                student.topper()

            case 7:

                student.average()

            case 8:

                print("Data saved successfully!")
                break

            case _:

                print("Invalid choice")

    except ValueError:

        print("Please enter valid numeric input")

#main.py