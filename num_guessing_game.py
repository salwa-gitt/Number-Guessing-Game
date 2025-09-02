import random

best_score = float('inf')


def specify_range():
    while True:

        try:
        
            min = int(input("Enter the minimum number: "))
            max = int(input("Enter the maximum number: "))

            if min < max:
        
                guess = random.randint(min, max)
                return guess, min, max
        
            else:
                print("Enter valid minimum and maximum value...")

        except ValueError:
            print("Please put a valid num...")        




def guess_num(min, max):

    while True:
        try:
            num = int(input(f"Guess the number between {min} and {max}: "))
            
            if num < min or num > max:
                print(f"Please enter a number between {min} and {max}...")
            else:
                return num
        
        except ValueError:
            print("Please enter a valid number")



    

def guessing_game(guess):

    global best_score
    attempts = 0
    attempts_limits = 5

    
    while True:


        ask = guess_num(min, max)
        attempts += 1
    
    
        if ask > guess:

            attempts_limits -= 1
            if attempts_limits == 0:
                print(f"You loose. The correct answer was {guess}.")
                
                break

            else:
                print(f"Too high! Try again.Attempts left: {attempts_limits}")
  
            
        
        elif ask < guess:

            attempts_limits -=1
            if attempts_limits == 0:
                print(f"You loose. The correct answer was {guess}.")
    
                break
            
            else:

                print(f"Too low! Try again.Attempts left: {attempts_limits}")

            
        
        else:
            print(f"Congratulations! You guessed the number in {attempts} attempts.")
            
            if attempts < best_score:
                best_score = attempts

            break
    if best_score == float('inf'):
        print("No best scores yet...")
    else:
        print(f"Best Score: {best_score}")

while True:

    guess, min, max = specify_range()

    guessing_game(guess)

    while True:
        play_again = str(input("Do you want to play again? (y/n): ")).strip().lower()
        if play_again == "y":
            break
        elif play_again == "n":
            print("Thanks for playing...")
            exit()
        else:
            print("Invalid text....")