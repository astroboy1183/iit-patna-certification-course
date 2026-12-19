# inheritance_examples.py

# -------------------------------
# 1. Hierarchical Inheritance
# -------------------------------
class Person:
    def __init__(self, name):
        self.name = name

    def get_details(self):
        return f"Name: {self.name}"


class Student(Person):  # Inherits from Person
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade

    def get_details(self):
        return f"Student: {self.name}, Grade: {self.grade}"


class Teacher(Person):  # Inherits from Person
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def get_details(self):
        return f"Teacher: {self.name}, Subject: {self.subject}"


# -------------------------------
# 2. Multilevel Inheritance
# -------------------------------
class Device:
    def __init__(self, brand):
        self.brand = brand

    def device_info(self):
        return f"Device Brand: {self.brand}"


class Phone(Device):  # Inherits from Device
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def device_info(self):
        return f"Phone: {self.brand} {self.model}"


class Smartphone(Phone):  # Inherits from Phone (multilevel)
    def __init__(self, brand, model, os):
        super().__init__(brand, model)
        self.os = os

    def device_info(self):
        return f"Smartphone: {self.brand} {self.model}, OS: {self.os}"


# -------------------------------
# Test Code
# -------------------------------
if __name__ == "__main__":
    # Hierarchical Inheritance
    s1 = Student("Alice", "A")
    t1 = Teacher("Bob", "Math")
    print(s1.get_details())   # Student: Alice, Grade: A
    print(t1.get_details())   # Teacher: Bob, Subject: Math

    # Multilevel Inheritance
    sp1 = Smartphone("Samsung", "Galaxy S24", "Android")
    print(sp1.device_info())  # Smartphone: Samsung Galaxy S24, OS: Android
