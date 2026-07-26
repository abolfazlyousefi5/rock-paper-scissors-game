import random
options = ["rock", "paper", "scissors"]

while True:

    user_choice = input("Choose (rock / paper / scissors / exit) :")

    if user_choice == "exit":
        print("The game is over. Bye.")
        break

    # بررسی اینکه ورودی کاربر معتبر باشد
    if user_choice not in options:
        print("Invalid input !")
        continue

    # انتخاب تصادفی کامپیوتر
    computer_choice = random.choice(options)

    # نمایش انتخاب‌ها
    print(f"Your: {user_choice}")
    print(f"Computer: {computer_choice}")

    # تعیین برنده
    if user_choice == computer_choice:
        print("Equal!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("You Winer")
    else:
        print("The computer beat you.")