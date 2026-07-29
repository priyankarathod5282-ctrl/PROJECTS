class Teacher:
    def mark_attendance(self, student):
        if student.present == true:
            print("Teacher has marked", student.name, "as present")
        else:
            print("Teacher has marked", student.name, "as absent")

class Student:
    def __init__(self, name, present):
        self.name = name
        self.present = present

t= Teacher()
student1 = Student("Priya",true)
student2 = Student("Rihan", false)

t.mark_attendance(student1)
t.mark_attendance(student2)
