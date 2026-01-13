# import random

# def play_game():
#     number = random.randint(1,100)
#     attempts = 0

#     while True:
#         guess = int(input('Enter your number:'))
        
#          attempt += 1
#          if guess < number:
#             print("too low")
#         elif guess > number:
#             print ('too high')
#         else:
#             print('Golu won')
#             print (attempts)
#             break
# play_game()

# guess computer vs goolues
import random
def play_game():
    original = random.randint(1,100)
    print(original)
    tries = 0
    while True:
        tries +=1
        print(f"try---{tries}")
        guess = int(input("guess the number "))
        if original == guess :
            print("you won ")
            break
        elif (guess < original):
            print("go bit higher")
        elif (guess > original):
            print("go bit lower")

play_game()