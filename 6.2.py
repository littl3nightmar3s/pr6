def delenie(a):
    return 100 / a

try:
    a = float(input("Введите число для деления: "))
    result = delenie(a)
    print(a, " = ", result)

except ValueError:
    print("Введите число!")
except ZeroDivisionError:
    print("Деление на ноль!")
except Exception as e:
    print("Произошла ошибка!", e)