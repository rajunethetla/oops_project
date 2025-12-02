# class  samplename:
#    name="Raju"
#    city="godavarikhani"
# obj1=samplename()
# obj2=samplename()
# obj3=samplename()
# print(obj1)
# print(obj2)
# print(obj3)

# class  InstaGram:
#     name="insta"
#     source="meta"
#     invented="mark jucker berg"
# obj1=InstaGram()
# obj2=InstaGram()
# obj3=InstaGram()
# print(obj1,obj2,obj3)
# print(obj1.name)
# print(obj2.source)
# print(obj3.name)
# obj1.name="fb"
# obj2.source="beta"
# print(obj2.source)
# print(obj1.name)

# class parent:
#     def pmethod(self):
#         print("iam a method from parent class")
#     def  pmethod2(self):
#         print("iam a method from parent class")
# class child(parent):
#     def  cmethod(self):
#         super().pmethod2()
#         print("iam a method from child  class")

# obj1=child()
# obj1.pmethod()
# obj1.pmethod2()
# obj1.cmethod()

# class chiranjeevi:
#     def c_assets(self):
#         self.c_assets=100
#         print(f"chiranjeevi assets is {self.c_assets}cr")
# class ramcharan(chiranjeevi):
#     def r_assets(self):
#         self.r_assets=50
#         print(f"ramcharan assets is {self.r_assets}cr")
#     def total_assets(self):
#         super().c_assets()
#         total_worth=self.c_assets+self.r_assets
#         print(f"{total_worth}cr")

# obj1=ramcharan()
# obj1.c_assets()
# obj1.r_assets()
# obj1.total_assets()

# class  parentactor():
#     def __init__(self,pname,pworth):
#         self.pname=pname
#         self.pworth=pworth
#         print(f"{self.pname} is the parent")
#     def  passets(self):
#         print(f"{self.pname} assets are {self.pworth}")
# class childactor(parentactor):
#     def __init__(self,pname,pworth,cname,cworth):
#         self.cname=cname
#         self.cworth=cworth
#         super().__init__(pname,pworth)
#         print(f"{self.cname} came from the reference from {self.pname}")
#     def cworth(self):
#         print(f"{self.cname} is having worth of {self.cworth}")
#     def total_assets(self):
#         total_worth=self.cworth+self.pworth
#         print(f"{total_worth}cr")

# obj1=childactor("chiranjeevi",100,"ramcharan",50)
# obj1.total_assets()
# obj1.passets()


# class father:
#     def __init__(self, fname, fworth):
#         self.fname = fname
#         self.fworth = fworth
#         print(f"{self.fname} is the father")

#     def f_assets(self):
#         print(f"{self.fname}'s assets are {self.fworth}cr")
# class mother:
#     def __init__(self, mname, mworth):
#         self.mname = mname
#         self.mworth = mworth
#         print(f"{self.mname} is the mother")

#     def m_assets(self):
#         print(f"{self.mname}'s assets are {self.mworth}cr")
# class child(father, mother):  
#     def __init__(self, fname, fworth, mname, mworth, cname, cworth):
#         self.cname = cname
#         self.cworth = cworth
#         father.__init__(self, fname, fworth)  
#         mother.__init__(self, mname, mworth)  
#         print(f"{self.cname} is the child of {self.fname} and {self.mname}")
#     def total_assets(self):
#         total = self.fworth + self.mworth + self.cworth
#         print(f"{self.cname}'s total family assets: {total}cr")

# obj = child("Chiranjeevi", 100, "Surekha", 80, "Ram Charan", 50)
# obj.f_assets()
# obj.m_assets()
# obj.total_assets()


# class Programmer:
#     def __init__(self, languages):
#         self.languages = languages
#         print("Programmer initialized")

#     def show_languages(self):
#         print(f"Knows programming languages: {', '.join(self.languages)}")
# class Manager:
#     def __init__(self, team_size):
#         self.team_size = team_size
#         print("Manager initialized")

#     def show_team_size(self):
#         print(f"Manages a team of {self.team_size} people")

# class Employee(Programmer, Manager):
#     def __init__(self, name, languages, team_size):
#         self.name = name
#         Programmer.__init__(self, languages)
#         Manager.__init__(self, team_size)
#         print(f"Employee {self.name} created")

#     def show_profile(self):
#         print(f" Profile of {self.name}")
#         self.show_languages()
#         self.show_team_size()

# emp1 = Employee("Aisha", ["Python", "JavaScript"], 5)
# emp1.show_profile()


# class Person:
#     def __init__(self, name, gender):
#         self.name = name
#         self.gender = gender
#     def show_person(self):
#         print(f"Name: {self.name}")
#         print(f"Gender: {self.gender}")
# class Student(Person):
#     def __init__(self, name, gender, school, grade):
#         super().__init__(name, gender)
#         self.school = school
#         self.grade = grade
#     def show_student(self):
#         print(f"School: {self.school}")
#         print(f"Grade: {self.grade}")
# class UniversityStudent(Student):
#     def __init__(self, name, gender, school, grade, university, degree, gpa):
#         super().__init__(name, gender, school, grade)
#         self.university = university
#         self.degree = degree
#         self.gpa = gpa
#     def show_university_student(self):
#         print("=== University Student Info ===")
#         self.show_person()
#         self.show_student()
#         print(f"University: {self.university}")
#         print(f"Degree: {self.degree}")
#         print(f"GPA: {self.gpa}")
# student = UniversityStudent("Raju", "Male", "Sri chaitanya junior college ", 
#                             "12th", "SR University", "B.Tech ECE", 8.01)
# student.show_university_student()


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def show_person_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
class Employee(Person):
    def __init__(self, name, age, emp_id, department, salary):
        super().__init__(name, age)
        self.emp_id = emp_id
        self.department = department
        self.salary = salary
    def show_employee_info(self):
        print(f"Employee ID: {self.emp_id}")
        print(f"Department: {self.department}")
        print(f"Salary: ${self.salary}")
class Manager(Employee):
    def __init__(self, name, age, emp_id, department, salary, project, team_size):
        super().__init__(name, age, emp_id, department, salary)
        self.project = project
        self.team_size = team_size
    def show_manager_info(self):
        self.show_person_info()
        self.show_employee_info()
        print(f"Project: {self.project}")
        print(f"Team Size: {self.team_size}")
mgr = Manager("Raju", 23, "EMP2025", "Engineering", 40000, "BMW Project", 8)
mgr.show_manager_info()











   



 