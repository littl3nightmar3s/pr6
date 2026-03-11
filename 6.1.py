def proverka(number):
    if number % 3 == 0:
        return True
    else:
        return False



number = int(input("Введите число: "))

if number % 3 == 0:
    print("Число делится на 3!")
else:
    print("Число не делится на 3 :(")