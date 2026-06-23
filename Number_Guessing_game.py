print("Number Guessing Game!")

number = (int(input("Enter Your Number: ")))

secret = 30

if number == secret:
    print("You Win")
elif number <= 5 or number >=55:
    print("Very Cold")
elif number <= 20 or number >= 40:
    print("Cold")
elif number <= 29 or number >=39:
    print("Warm")

