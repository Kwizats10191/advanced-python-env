class Employee:
    def __init__(self, name, salary):
        self._name = name          # protected (encapsulation)
        self._salary = salary

    def get_salary(self):
        return self._salary

    def get_role(self):
        return "Employee"

    def get_name(self):
        return self._name


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self._bonus = bonus

    def get_role(self):
        return "Manager"

    def get_bonus(self):
        return self._bonus


def print_employees(employees):
    for emp in employees:
        output = (
            f"Name: {emp.get_name()}, "
            f"Role: {emp.get_role()}, "
            f"Salary: {emp.get_salary()}"
        )

        if isinstance(emp, Manager):
            output += f", Bonus: {emp.get_bonus()}"

        print(output)


if __name__ == "__main__":
    employees = []

    count = int(input("How many employees? "))

    for _ in range(count):
        name = input("Enter name: ")
        role = input("Enter role (employee/manager): ").lower()
        salary = float(input("Enter salary: "))

        if role == "manager":
            bonus = float(input("Enter bonus: "))
            employees.append(Manager(name, salary, bonus))
        else:
            employees.append(Employee(name, salary))

    print("\nEmployee list:")
    print_employees(employees)
