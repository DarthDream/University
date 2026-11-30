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