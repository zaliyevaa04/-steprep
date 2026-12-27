result = []


def divider(a, b):
    if a < b:
        raise ValueError
    if b > 100:
        raise IndexError
    return a / b


data = {10: 2, 2: 5, "123": 4, 18: 0, (67, 67): 15, 8: 4}  # nado neizmenyayemoye a [] izenyayemoye

for key in data:  # try except stobi srazu oshibku ne vidovala
    try:
        res = divider(key, data[key])  # key a ne kem
        result.append(res)
    except ValueError:
        print("Исключение: ValueError")
    except IndexError:
        print("Исключение: IndexError")
    except TypeError:
        print("Исключение: TypeError")
    except ZeroDivisionError:
        print("Исключение: ZeroDivisionError")

print(result)