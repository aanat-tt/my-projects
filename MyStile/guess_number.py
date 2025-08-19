import random

secret = random.randint(1, 100)
tries = 7
print("Я загадал число 1..100. У тебя", tries, "попыток.")

while tries > 0:
    guess = int(input("Твой вариант: "))
    if guess == secret:
        print("Правильно! 🎉")
        break
    elif guess < secret:
        print("Больше")
    else:
        print("Меньше")
    tries -= 1

if tries == 0:
    print("Увы! Число было:", secret)
