from models.student import*
from models.teacher import*
from models.course import*
from models.enrollment import*

class University:
    def __init__(self,name):
        self.name=name

        self.students=[]
        self.teachers=[]
        self.courses=[]
        self.enrollments=[]

    def addStudent(self):
        name = input("Enter name: ")
        surname = input("Enter surname: ")
        age = int(input("Enter age: "))
        studentID = input("Enter student ID: ")
        scholarshipID = input("Enter scholarship ID: ")

        for student in self.students:
            if student.studentID == studentID:
                print("Student already exists!")
                return

        student = Student(name, surname, age, studentID, scholarshipID)
        self.students.append(student)
        print("Student added successfully!")