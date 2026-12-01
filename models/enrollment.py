from models.student import*
from models.teacher import*
from models.course import*
from dataclasses import dataclass

@dataclass
class Enrollment:
    student:Student
    course:Course

    def getInfo(self):
        return(
           f"{self.student.name}"
           f"{self.course.title}"
        )