# import os
# from statistics import mean

# class FileNotFoundCustomError(Exception):
#     pass

# filename = "marks.txt"

# try:
#     if not os.path.exists(filename):
#         raise FileNotFoundCustomError("Marks file not found!")

#     with open(filename, "r") as file:
#         marks = list(map(int, file.read().split()))

#     print("Average:", mean(marks))
#     print("Highest:", max(marks))
#     print("Lowest:", min(marks))

# except FileNotFoundCustomError as e:
#     print(e)




import os
from datetime import datetime

class InvalidSalaryError(Exception):
    pass

filename = "salary.txt"

try:
    if not os.path.exists(filename):
        print("Salary file not found!")
    else:
        with open(filename, "r") as file:
            salaries = list(map(int, file.read().split()))

        for salary in salaries:
            if salary < 0:
                raise InvalidSalaryError("Negative salary is not allowed!")

        print("Report Generated On:",
              datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print("Total Salary:", sum(salaries))
        print("Highest Salary:", max(salaries))
        print("Lowest Salary:", min(salaries))

except InvalidSalaryError as e:
    print(e)