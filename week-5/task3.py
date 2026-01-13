class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age

    def get_info(self):
        return f"Name: {self._name}, Age: {self._age}"


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self._student_id = student_id

    def get_info(self):
        return f"Student Name: {self._name}, Age: {self._age}, ID: {self._student_id}"


if __name__ == "__main__":
    name = input("Enter name: ")
    age = int(input("Enter age: "))

    choice = input("Is this person a student? (yes/no): ").lower()

    if choice == "yes":
        student_id = input("Enter student ID: ")
        person = Student(name, age, student_id)
    else:
        person = Person(name, age)

    print(person.get_info())
