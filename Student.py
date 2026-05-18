class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def format(self):
        return {
            "Name": self.name,
            "Roll_NO": self.roll_no,
            "Marks": self.marks
        }
    
#Student.py