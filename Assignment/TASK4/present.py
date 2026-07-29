class Teacher:
    def mark_attendance(self, student):
        if student.present == True:
            print("Teacher has marked as present")
        else:
            print("Teacher has marked as absent")

class Student:
    def __init__(self, name, present):
        self.name = name
        self.present = present

student_name = input("Enter student name: ")
status = input("Is the student present? (yes/no): ")

if status== "yes":
    present_status = True
else:
    present_status = False

# Create student object
student1 = Student(student_name, present_status)

# Teacher marks attendance
t= Teacher()
t.mark_attendance(student1)
