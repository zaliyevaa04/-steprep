class Student:
    def __init__(self, height: int = 160, gender: str = "male"):
        self.height = height
        self.gender = gender

nick = Student(height=187)

mira = Student(gender="female")

print(nick.height, nick.gender)
print(mira.height, mira.gender)
