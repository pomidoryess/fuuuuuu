import random

number = random.randint(1, 10)

print("Вгадай число від 1 до 10!")
print("У тебе є 3 спроби.")

for i in range(3):
    guess = int(input("Введіть число: "))

    if guess == number:
        print("Вітаю! Ти вгадав число!")
        break
    elif guess > number:
        print("Менше!")
    else:
        print("Більше!")

else:
    print(f"Спроби закінчилися! Загадане число: {number}")
