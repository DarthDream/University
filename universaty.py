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

    def addTeacher(self):
        name = input("Enter name: ")
        surname = input("Enter surname: ")
        age = int(input("Enter age: "))
        teacherID = input("Enter teacher ID: ")
        salary = float(input("Enter salary: "))

        for teacher in self.teachers:
            if teacher.teacherID == teacherID:
                print("Teacher already exists!")
                return

        teacher = Teacher(name, surname, age, teacherID, salary)
        self.teachers.append(teacher)
        print("Teacher added successfully!")

    def addCourse(self):
        courseID = input("Enter course ID: ")
        title = input("Enter course title: ")
        teacherID = input("Enter teacher ID: ")

        for course in self.courses:
            if course.courseID == courseID:
                print("Course already exists!")
                return

        teacher = self.findTeacher(teacherID)

        if teacher is None:
            print("Teacher not found!")
            return

        course = Course(courseID, title, teacher)
        self.courses.append(course)
        teacher.addCourse(course)

        print("Course added successfully!")

    def showStudents(self):
        if not self.students:
            print("No students found!")
            return

        for student in self.students:
            print(student)

    def showStudents(self):
        if not self.students:
            print("No students found!")
            return

        for student in self.students:
            print(student)

    def showCourses(self):
        if not self.courses:
            print("No courses found!")
            return

        for course in self.courses:
            print(f"""
Course ID: {course.courseID}
Title: {course.title}
Teacher: {course.teacher.name}
Students: {len(course)}
""")

    def findStudent(self, studentID=None):
        if studentID is None:
            studentID = input("Enter student ID: ")

        for student in self.students:
            if student.studentID == studentID:
                return student

        return None
    
    def findCourse(self, courseID=None):
        if courseID is None:
            courseID = input("Enter course ID: ")

        for course in self.courses:
            if course.courseID == courseID:
                return course

        return None

    def findTeacher(self, teacherID=None):
        if teacherID is None:
            teacherID = input("Enter teacher ID: ")

        for teacher in self.teachers:
            if teacher.teacherID == teacherID:
                return teacher

        return None
