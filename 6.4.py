def bilet(a):
    if len(a) % 2 != 0:
        return None

    polovina = len(a) // 2
    first = a[:polovina]
    second = a[polovina:]

    sumFirst = 0
    for sum in first:
        sumFirst += int(sum)
    sumSec = 0
    for sum in second:
        sumSec += int(sum)

    return sumFirst == sumSec


x = input("Введите номер билета (четное количество цифр): ")

result = bilet(x)
if result is None:
    print("Количество цифр должно быть чктным!")
elif result:
    print("Билет счастливый!")
else:
    print("Обычный билет!")