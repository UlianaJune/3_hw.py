ДЗ 3/1

def find_largest_number(num1, num2):
    if num1 > num2:
        print(f"Наибольшее число: [num1]")
    elif num2 > num1:
        print(f"Наибольшее число: [num2]")
    else:
        print(f"Оба числа равны: [num1]")

ДЗ 3/2

def number(a,b):
    if abs(a - b) == 135:
        print ("Да")
    else:
        print ("Нет")
number(136, 200)

ДЗ 3/3
ef number(month):
    if month in (1, 2, 12):
        print("Зима")
    elif month in (3, 4, 5):
        print("Весна")
    elif month in (6, 7, 8):
        print("Лето")
    elif month in (9, 10, 11):
        print("Осень")
number(6)

ДЗ 3/4
def check_numbers(a, b, c):
    if a > 10 and b > 10 and c > 10:
        print("yes")
    else:
        print("no")
