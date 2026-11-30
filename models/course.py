from dataclasses import dataclass, field

@dataclass
class Course:
    courseID: str
    title: str
    teacher: object
    student: list = field(default_factory=list)

    def addStudent(self, student):
        if student not in self.student:
            self.student.append(student)
        else:
            print("404")

    def removeStudent(self, student):
        if student in self.student:
            self.student.remove(student)
        else:
            print("404")

    def __len__(self):
        return len(self.student)