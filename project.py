import  random
def guessing_game():
    number = random.randint(1,50)
    attempts = 0
    
    print("guess a number between  1 and 50")
    while True:
        guess = int(input("your guess:"))
        attempts +=1

        if guess < number:
            print("too low!")
        elif guess > number:
            print("too high!")
        else:
            print(f" correct! you guessed it in {attempts} tries.")
            break
guessing_game()