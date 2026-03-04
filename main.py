
# 4.1

password = input("Введите пароль: ")
confirm = input("Подтвердите пароль: ")

if password == confirm:
    print("Пароль принят")
else:
    print("Пароль не принят")
# 4.2

seat = int(input("Введите номер места: "))

if 1 <= seat <= 54:
    if seat <= 36:
        if seat % 2 == 0:
                print("Верхнее место в купе")
        else:
                print("Нижнее место в купе")
    else:
        if seat % 2 == 0:
                print("Верхнее боковое место")
        else:
                print("Нижнее боковое место")
else:
    print("Неверный номер места")
# 4.3

year = int(input("Введите год: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"Год {year} - високосный")
else:
    print("Это год не високосный")
 # 4.4

color1 = input("Введите первый цвет: ").lower()
color2 = input("Введите второй цвет: ").lower()

valid_colors = ["красный", "синий", "желтый"]

if color1 not in valid_colors or color2 not in valid_colors:
    print("Ошибка: введены неверные цвета")

elif (color1 == "красный" and color2 == "синий") or \
        (color1 == "синий" and color2 == "красный"):
    print("Фиолетовый")

elif (color1 == "красный" and color2 == "желтый") or \
        (color1 == "желтый" and color2 == "красный"):
    print("Оранжевый")

elif (color1 == "синий" and color2 == "желтый") or \
        (color1 == "желтый" and color2 == "синий"):
    print("Зеленый")

else:
    print("Одинаковые цвета — новый цвет не образуется")
