'''A company wants to generate employee salary reports
write a program to:
1.Accept employee details
2.Store them in employee.txt
3.calculate total salary expenditure
(total=0+salary)
4.display employee report
sample input:
enter the employee name: meghana
enter the salary:50000

output:
Employee Report
meghana 50000
Total expenditure:50000
'''
class EmployeeSalary:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_expenditure(self):
        return self.salary


try:
    name = input("Enter employee name: ")
    salary = float(input("Enter salary: "))

    employee = EmployeeSalary(name, salary)

    # Store details in file
    with open("employee.txt", "w") as file:
        file.write(f"{employee.name} {employee.salary}\n")

    total = employee.calculate_expenditure()

    print("\nEmployee Report")
    print(employee.name, employee.salary)
    print("Total Expenditure:", total)

except ValueError:
    print("Invalid salary! Please enter a numeric value.")
except Exception as e:
    print("Error:", e)