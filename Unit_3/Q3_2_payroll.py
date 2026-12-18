# Name: Animesh Bhawnani
# Roll Number: RU-25-10194
# Unit: 3 | Question: 3.2 - University Employee and Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department, f"Rs. {self.calculate_salary():,.2f}")


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        hra = self.base_salary * 0.20
        da = self.base_salary * 0.10
        bonus = 2000
        return self.base_salary + hra + da + bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, rate)
        self.hours = hours

    def calculate_salary(self):
        return self.base_salary * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance / 100


staff = []
n = int(input("Enter number of employees: "))

for i in range(n):
    print("\n1. Full Time Employee")
    print("2. Part Time Employee")
    print("3. Intern")

    ch = int(input("Enter choice: "))
    emp_id = input("Enter employee ID: ")
    name = input("Enter name: ")
    dept = input("Enter department: ")

    if ch == 1:
        salary = float(input("Enter base salary: "))
        obj = FullTimeEmployee(emp_id, name, dept, salary)

    elif ch == 2:
        rate = float(input("Enter hourly rate: "))
        hours = float(input("Enter hours worked: "))
        obj = PartTimeEmployee(emp_id, name, dept, rate, hours)

    elif ch == 3:
        stipend = float(input("Enter stipend: "))
        attendance = float(input("Enter attendance percentage: "))
        obj = Intern(emp_id, name, dept, stipend, attendance)

    else:
        print("Invalid choice")
        continue

    staff.append(obj)

print("\nMonthly Payroll")
total = 0

for person in staff:
    person.display_info()
    total += person.calculate_salary()

print(f"Total expenditure: Rs. {total:,.2f}")