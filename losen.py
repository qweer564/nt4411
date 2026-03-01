

# class Student:
#     def __init__(self, name, age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade

#     def display_info(self):
#         print("Студент:", self.name, "Вік:", self.age, "Бал:", self.grade)


# student1 = Student("Артем", 19, 95.5)

# student1.display_info()

# def calculator():
#     a = float(input("Введіть перше число: "))
#     b = float(input("Введіть друге число: "))
#     operation = input("Введіть дію (+, -, *, /): ")

#     if operation == "+":
#         print("Результат:", a + b)

#     elif operation == "-":
#         print("Результат:", a - b)

#     elif operation == "*":
#         print("Результат:", a * b)

#     elif operation == "/":
#         if b == 0:
#             print("Ділення на нуль!")
#         else:
#             print("Результат:", a / b)

#     else:
#         print("Невідома операція")


# calculator()

# import requests
# help(requests)

def first_function():
    pass

class Human:
    pass

print(first_function.__name__)


intro_list = []

for method in dir(intro_list):

    print(method)