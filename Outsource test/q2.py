"""Create an Inheritance program using School System: (3 Marks)
• Class Person -> walk(), talk()
• Class Teacher(Person) -> teach()
• Class Student(Person) -> study()
Create objects of Teacher and Student, call all methods including inherited ones."""


class Person:
    def walk(self):
        print("Person can walk")

    def talk(self):
        print("Person can talk")


class Teacher(Person):
    def teach(self):
        print("Teacher are teaching to students")


class Students(Person):
    def study(self):
        print("Student are studing their subjects")


# objects
t = Teacher()
t.walk()
t.talk()

s = Students()
s.walk()
s.talk()
