# 2
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def introduce(self):
        print(f"Ism: {self.name}, Yosh: {self.age}, Jins: {self.gender}")


class Student(Person):
    def __init__(self, name, age, gender, grade, university):
        super().__init__(name, age, gender)
        self.grade = grade
        self.university = university

    def introduce(self):
        super().introduce()
        print(f"Kurs: {self.grade}, Universitet: {self.university}")


s = Student("Ali", 20, "Erkak", 2, "TATU")
s.introduce()
