from Student import Student
import json
import os


class StudentManager:

    def __init__(self):

        # create file if not exists
        if not os.path.exists("students.json"):
            with open("students.json", "w") as f:
                json.dump({}, f)

    def ViewAll(self):

        with open("students.json", "r") as file_read:
            studentlist = json.load(file_read)

        return studentlist

    def AddStudent(self, name, roll, marks):

        with open("students.json", "r") as file:
            data = json.load(file)

        # duplicate roll check
        if str(roll) in data:
            print("Roll number already exists!")
            return

        obj = Student(name, roll, marks)

        ans = obj.format()

        data[str(roll)] = ans

        with open("students.json", "w") as f:
            json.dump(data, f, indent=4)

        print("Student added successfully!")

    def Search(self, roll):

        with open("students.json", "r") as file_read:
            studentlist = json.load(file_read)

        if str(roll) in studentlist:
            return studentlist[str(roll)]

        return "Student not found"

    def update(self, roll, marks):

        with open("students.json", "r") as f:
            data = json.load(f)

        if str(roll) not in data:
            print("Student not found")
            return

        data[str(roll)]["Marks"] = marks

        with open("students.json", "w") as fw:
            json.dump(data, fw, indent=4)

        print("Marks updated successfully!")

    def delete(self, roll):

        with open("students.json", "r") as f:
            data = json.load(f)

        if str(roll) not in data:
            print("Student not found")
            return

        del data[str(roll)]

        with open("students.json", "w") as fw:
            json.dump(data, fw, indent=4)

        print("Student deleted successfully!")

    def topper(self):

        with open("students.json", "r") as f:
            data = json.load(f)

        if len(data) == 0:
            print("No students found")
            return

        topper = max(data.values(), key=lambda x: x["Marks"])

        print("Topper:")
        print(topper)

    def average(self):

        with open("students.json", "r") as f:
            data = json.load(f)

        if len(data) == 0:
            print("No students found")
            return

        total = 0

        for student in data.values():
            total += student["Marks"]

        avg = total / len(data)

        print("Class Average:", avg)