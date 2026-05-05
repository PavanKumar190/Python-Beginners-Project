"""
Generate the a random number
Ask the user to make a guess
If  number is matching 
   Print Congratulations! You guessed the number
If guess < number 
   Print too low
If  guess  > number
   Print too high
Else 
    Print a error     


"""






import random
random_num =  random.randint(1,100)

while True:
    try:
        guess = int(input("Guess the number between 1 and 100: "))
        if guess < random_num:
            print("Too low!")
        elif guess > random_num:
            print("Too High!")
        else:
            print("Congratulations! You guessed the number")
            break
        
    except ValueError:    
        print("Please enter a valid number")            
