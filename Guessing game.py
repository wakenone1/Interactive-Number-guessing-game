import random
print("WELOCOME TO HAZBI'S GUESSING GAME!!!")
low = int(input("Choose the lowest integer : "))
high = int(input("Choose the highest integer : "))
num = random.randint(low, high)
setter = int(input("How many attempts do you need? : "))
attempts = 1
user = ""
while setter != 0:
    user = int(input(f"Guess the number between {low} and {high} : "))
    if user > num:
        setter -= 1
        attempts += 1
        print(f"No, it's lower. {setter} tries remaining.")
    elif user < num:
        setter -= 1
        attempts += 1
        print(f"No, it's higher. {setter} tries remaining.")
    elif user == num:
        print(f"You guessed it!. It's {num}, yes! And guessed it in {attempts} tries.")
        break
    else:
        print("I don't understand it.")
else:
    print("You are out of attempts. You lost!")