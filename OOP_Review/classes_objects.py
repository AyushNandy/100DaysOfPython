class Student:
    def __init__(self, name, age, grade):
        # What is self? This variable is important because it receives the object calling the method
        self.name = name
        self.age = age
        self.grade = grade
        # When we declare variables using self it allows us to store a temporary instance into a variable

    def greeting(self):
        print(f'Hello {self.name}! I am {self.age} years old. I am in grade {self.grade}.')


mark = Student('Mark', 10, 1)
mark.greeting()


