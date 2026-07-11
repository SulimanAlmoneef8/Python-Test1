print("Number Guessing Game!")
secret = 27
attempts = 5

print("Guess a nmber between 1 and 50")

while attempts > 0:
    guess = int(input("Pick a number: "))
    if guess == secret:
        print("You win!")
        break

    diff = (secret - guess)

    if diff >= 20:
        print("Ice cold🧊")
    elif diff >= 10:
        print("Cold")
    elif diff >= 5:
        print("Warm")
    else:
        print("Hot🔥")