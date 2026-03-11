def magic(data):
    try:
        d, m, g = data.split('.')
        day = int(d)
        month = int(m)
        year = int(g)
        last = year % 100
        if day * month == last:
            return True
        else:
            return False
    except:
        return False


data = input("Введите дату дд.мм.гггг: ")

if magic(data):
    print("Дата магическая!")
else:
    print("Дата обычная!")