# Простой калькулятор: + - * /
a = float(input("Первое число: "))
op = input("Операция (+ - * /): ").strip()
b = float(input("Второе число: "))

if op == "+":
    print("Результат:", a + b)
elif op == "-":
    print("Результат:", a - b)
elif op == "*":
    print("Результат:", a * b)
elif op == "/":
    if b == 0:
        print("Ошибка: деление на ноль")
    else:
        print("Результат:", a / b)
else:
    print("Неизвестная операция")
