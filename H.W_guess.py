import random
random.seed(1)
number = random.randint(1,100)
number_of_guesses = 1
best_score = None
while True:
    user_guess = input("guess my number, (1 - 100), type"
                       " 'exit' to stop playing: ")
    if user_guess == "exit":
        break
    while int(user_guess) != number:
        if int(user_guess) > number:
            print("too high")
            number_of_guesses+= 1
        elif int(user_guess) < number:
            print("too low")
            number_of_guesses += 1
        user_guess = input()
    print(f"you are correct! the number is: {number} "
          f"it took you {number_of_guesses} guesses")
    number = random.randint(1, 100)
    if best_score is None or best_score > number_of_guesses:
        best_score = number_of_guesses
print(f"your best score is {best_score}")
