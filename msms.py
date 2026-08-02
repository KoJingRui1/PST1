class student:
    def __init__(self,student_id, name):
        self.id = student_id
        self.name = name
        self.enrolled_in = []

class teacher:
    def __init__(self,teacher_id, name, specialize):
        self.id = teacher_id
        self.name = name
        self.specialize = specialize

student_db = []
teacher_db = []
next_student_id = 1
next_teacher_id = 1