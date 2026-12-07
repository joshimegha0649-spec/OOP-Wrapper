class Person:
    def __init__(self, person_name, person_age):
        self.name = person_name
        self.age = person_age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

class Employee:
    def __init__(self, employee_name, employee_age, employee_id=None, salary=0):
        self.name = employee_name
        self.age = employee_age
        self.__employee_id = employee_id
        self.__salary = salary

    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = salary

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.__employee_id)
        print("Salary:", self.__salary)

class Manager(Employee):
    def __init__(self, manager_name, manager_age, employee_id, salary, department):
        super().__init__(manager_name, manager_age, employee_id, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:", self.department)

class Developer(Employee):
    def __init__(self, developer_name, developer_age, employee_id, salary, programming_language):
        super().__init__(developer_name, developer_age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print("Programming language:", self.programming_language)

print("--- Python OOP Project: Employee Management System ---")

employee_list = []

while True:
    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    user_choice = int(input("\nEnter your choice: "))

    match user_choice:

        case 1:
            person_name = input("Enter name: ")
            person_age = int(input("Enter Age: "))

            person_object = Person(person_name, person_age)
            employee_list.append(person_object)

            print(f"\nPerson created with name: {person_name} and age: {person_age}")

        case 2:
            employee_name = input("Enter name: ")
            employee_age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))

            employee_object = Employee(employee_name, employee_age, employee_id, salary)
            employee_list.append(employee_object)

            print(f"\nEmployee created with name: {employee_name}, age: {employee_age}, ID: {employee_id}, and salary: ${salary}.")

        case 3:
            manager_name = input("Enter name: ")
            manager_age = int(input("Enter Age: "))
            employee_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))
            department = input("Enter Department: ")

            manager_object = Manager(manager_name, manager_age, employee_id, salary, department)
            employee_list.append(manager_object)

            print(f"\nManager created with name: {manager_name}, age: {manager_age}, ID: {employee_id}, salary: ${salary}, and department: {department}")

        case 4:
            if len(employee_list) == 0:
                print("Record not found")

            else:
                print("\nChoose details to show:")
                print("1. Person")
                print("2. Employee")
                print("3. Manager")

                detail_choice = int(input("Enter your choice: "))

                match detail_choice:

                    case 1:
                        for employee_data in employee_list:
                            if type(employee_data) == Person:
                                print("\nPerson Details:")
                                employee_data.display()

                    case 2:
                        for employee_data in employee_list:
                            if type(employee_data) == Employee:
                                print("\nEmployee Details:")
                                employee_data.display()

                    case 3:
                        for employee_data in employee_list:
                            if type(employee_data) == Manager:
                                print("\nManager Details:")
                                employee_data.display()

                    case _:
                        print("Invalid choice. Please enter valid choice!")

        case 5:
            print("\nExiting the system. All resources have been freed.\n")
            print("Goodbye!")
            break

        case _:
            print("\nInvalid choice. Please enter valid choice!")
