import random

ramdom_number = random.randint(1, 100)
print(ramdom_number)

while True:
    try:
        input_number = int(input("Guess the number between 1 and 100: "))
        
        if input_number < ramdom_number:
            print("Too low")
        elif input_number > ramdom_number:
            print("Too high")
        else:
            print("Correct")
            break
    except ValueError:
        print("Please enter a valid number")

