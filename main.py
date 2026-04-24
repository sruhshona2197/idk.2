class StudentGrade:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def check_pass(self):
        if self.grade >= 60:
            return f"{self.name} o'tdi"
        else:
            return f"{self.name} yiqildi"

    def info(self):
        return f"Ism: {self.name}, Baho: {self.grade}"

  student1 = StudentGrade("Ali", 75)
print(student1.info())       
print(student1.check_pass())

student2 = StudentGrade("Ali", 50)
print(student2.check_pass()) 
